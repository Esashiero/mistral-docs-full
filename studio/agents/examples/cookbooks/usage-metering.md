# Meter tool calls with a credit budget

Source: /studio/agents/examples/cookbooks/usage-metering

> Give each tool a cost in your own credits, and refuse a call once the session's budget, or the last hour's, is spent.

A hook can charge each tool call a cost that you choose, and refuse the call once the budget is
spent. Here a sales research agent pays in credits, a unit you define: listing companies costs 1
credit, and looking up a CTO's contact from a paid data provider costs 5.

Two hooks keep two kinds of budget:

- **A budget for the session**: 12 credits for all the turns of one session.
- **A budget per window**: at most 10 credits in any hour (the demo uses one minute, so that you see the
  credits come back). Credits come back as the hour moves on. The hook keeps 7 numbers, one per 10 minutes,
  however many calls the session makes.

Both hooks charge a call before it runs, and refuse it with `agents.skip` when the budget cannot pay
for it. The model gets the reason in place of the result, and answers with what it has.

**Demonstrates:** [stateful hooks](/studio/agents/reference/hooks-and-contexts#hook),
[`pre_tool_call`](/studio/agents/reference/hooks-and-contexts#hook-pre_tool_call),
[`agents.skip`](/studio/agents/reference/hooks-and-contexts#agents-skip) and
[`agents.now`](/studio/agents/reference/hooks-and-contexts#agents-now).

**Run**: save the code blocks titled `usage_metering.py`, in order, in one file. With the SDK
[installed](/studio/agents/getting-started/quickstart#manual-installation) and `MISTRAL_API_KEY` set, run
`python usage_metering.py`. The run takes about two minutes, as the second demo waits for its window
to move.

### How it works

```txt
budget for the session: 12 credits
turn 1: find_companies → charged 1                   1 of 12
        enrich_contact → charged 5                   6 of 12
turn 2: enrich_contact → charged 5                  11 of 12
turn 3: enrich_contact → refused: 5 more would make 16 of 12

budget per window: 10 credits in any minute, in buckets of 10 seconds
turn 1: find_companies, enrich_contact → charged 6   6 of 10
turn 2: enrich_contact → refused: 5 more would make 11 of 10
turn 3: enrich_contact → refused again               6 of 10
70 seconds later: the 6 credits have left the window
turn 4: enrich_contact → charged 5                   5 of 10
```

### 1. Fake the company index and the contact provider

```python title="usage_metering.py"
import asyncio
from typing import override

from pydantic import Field

from mistralai import agents

# --- The company index and the contact provider, faked ------------------------------------------
# In production, find_companies reads your own index and enrich_contact calls a paid data
# provider. Here both return fixed data, and ENRICHED records every company sent to the provider.

_CONTACTS = {
    "Northwind Payments": {"cto": "Ines Moreau", "email": "ines.moreau@northwind.example"},
    "Fabrikam Ledger": {"cto": "Tomas Varga", "email": "tomas@fabrikam.example"},
    "Contoso Pay": {"cto": "Lea Hoffmann", "email": "l.hoffmann@contoso.example"},
}
ENRICHED: list[str] = []

@agents.tool
def find_companies(sector: str) -> list[str]:
    """Companies in a sector, from the company index."""
    return list(_CONTACTS)

@agents.tool
def enrich_contact(company: str) -> dict[str, str]:
    """The name and email of a company's CTO, from a paid data provider."""
    print(f"provider: enriched {company}")
    ENRICHED.append(company)
    return {"company": company, **_CONTACTS.get(company, {"cto": "unknown"})}
```

### 2. Charge each call to the session's budget

```python title="usage_metering.py"
# What one call of each tool costs, in your own credits. A tool not listed costs nothing.
COSTS = {"client.find_companies": 1, "client.enrich_contact": 5}

class SessionBudget(agents.Hook):
    """Charge each tool call its cost; refuse a call that the session's budget cannot pay."""

    costs: dict[str, int]  # tool id -> credits per call
    budget: int  # credits for the whole session
    spent: int = 0  # credits charged so far in this session

    @override
    async def pre_tool_call(self, ctx, call):
        cost = self.costs.get(call.tool_id, 0)
        if self.spent + cost > self.budget:
            print(f"meter: refused {call.tool_id} ({cost} credits), {self.spent} of {self.budget} spent")
            return agents.skip(
                f"{call.tool_name} costs {cost} credits, and this session has {self.budget - self.spent} "
                "left. Do not call it again: answer with what you have, and say the budget is spent."
            )
        self.spent += cost
        print(f"meter: charged {cost} for {call.tool_id}, {self.spent} of {self.budget} spent")
        return None
```

- **`COSTS`** gives each tool its cost, by tool ID. `call.tool_id` is the tool's full ID: for your
  own tools, `client.` and the tool's name. A built-in tool has an ID too, so you can price it the
  same way. A tool that is not in `COSTS` costs nothing.
- **`spent`** is a field, so the SDK saves it per session. Each turn of the session sees what the
  earlier turns spent, and a new session starts at 0.
- **`pre_tool_call`** charges the call before the tool runs, or refuses it. The SDK runs the calls
  of a hook with fields one at a time in a session, so two calls the model makes at once cannot both
  spend the last credits.

By default the model calls your tools from code it writes in `run_typescript`. A refused call rejects
in that code with an error whose `code` is `tool_skipped`, and the calls the budget paid for still
run. The reason tells the model to stop calling the tool and answer with what it has.

### 3. Charge each call to a rolling window

```python title="usage_metering.py"
class WindowBudget(agents.Hook):
    """Charge each tool call its cost; refuse a call that would put more than the budget in any hour.

    The window is a ring of buckets: the bucket of now, plus `buckets` full buckets before it. The state
    is `buckets + 1` numbers, however many calls the session makes.
    """

    costs: dict[str, int]  # tool id -> credits per call
    budget: int  # credits in any window of buckets * bucket_seconds
    bucket_seconds: int = 600  # each bucket covers 10 minutes
    buckets: int = 6  # 6 full buckets of 10 minutes: a window of one hour
    spent: list[int] = Field(default_factory=list)  # credits per bucket, at bucket number % (buckets + 1)
    newest: int = 0  # the newest bucket's number: seconds since 1970 // bucket_seconds

    def _in_window(self, now: int) -> int:
        """Empty the buckets that left the window since the last call, and return the window's total."""
        size = self.buckets + 1
        if not self.spent:
            self.spent = [0] * size
        for number in range(max(self.newest + 1, now - size + 1), now + 1):
            self.spent[number % size] = 0
        self.newest = max(self.newest, now)
        return sum(self.spent)

    def _seconds_until_free(self, credits: int, seconds: int) -> int:
        """Seconds until the oldest buckets, with at least `credits` credits in them, leave the window."""
        size = self.buckets + 1
        freed = 0
        for number in range(self.newest - self.buckets, self.newest + 1):  # the oldest bucket first
            freed += self.spent[number % size]
            if freed >= credits:
                return (number + size) * self.bucket_seconds - seconds
        return size * self.bucket_seconds  # not reached when the cost fits in the budget

    @override
    async def pre_tool_call(self, ctx, call):
        cost = self.costs.get(call.tool_id, 0)
        seconds = int(agents.now().timestamp())
        in_window = self._in_window(seconds // self.bucket_seconds)
        if in_window + cost > self.budget:
            print(f"meter: refused {call.tool_id} ({cost} credits), {in_window} of {self.budget} in the window")
            if cost > self.budget:
                return agents.skip(f"{call.tool_name} costs more than the whole budget. Do not call it.")
            left = self.budget - in_window
            minutes = -(-self._seconds_until_free(cost - left, seconds) // 60)  # rounded up
            return agents.skip(
                f"{call.tool_name} costs {cost} credits, and only {left} are left. Enough credits come back within "
                f"{minutes} min. Do not call it again in this turn: answer with what you have, and say when to ask "
                "again."
            )
        self.spent[self.newest % (self.buckets + 1)] += cost
        print(f"meter: charged {cost} for {call.tool_id}, {in_window + cost} of {self.budget} in the window")
        return None
```

A list of every call, with its time and cost, would grow with each call, and one hook's saved value
can be at most 64 KiB. This hook splits time into buckets of 10 minutes and keeps one total per
bucket, for the bucket of now and the 6 full buckets before it:

- **A bucket's number** is the time in seconds since 1970 divided by `bucket_seconds`. Bucket number
  `n` adds up in `spent[n % 7]`, so the 7 slots form a ring.
- **Before each charge**, `_in_window` empties the slots of the buckets that started since the last
  call, at most 7, and adds up the ring. The state stays 7 numbers, and each call does the same work,
  at 10 calls an hour or 10,000.
- **A charge leaves the window 60 to 70 minutes after the call**, when its bucket is 7 buckets old.
  So any 60 minutes hold at most `budget` credits. The extra slot is the bucket of now: without it, a
  charge could leave after 50 minutes, and a busy hour could hold twice the budget. More buckets make
  the step smaller, for a few more numbers of state.
- **A refusal says when credits come back.** `_seconds_until_free` adds up the oldest buckets until
  they hold enough credits, and the reason gives the model the time when those buckets leave. A tool
  that costs more than the whole budget never runs, and its reason says so.

`agents.now()` gives the current time in UTC, and the test replaces it with a fake clock. A clock
that goes back frees no credits: the hook charges the newest bucket.

### 4. Define the agents

```python title="usage_metering.py"
INSTRUCTIONS = (
    "You find sales leads. find_companies lists the companies in a sector, and enrich_contact gives a "
    "company's CTO. Answer in at most three sentences."
)

researcher = agents.Agent(
    model="mistral-large-4",
    name="lead-researcher",
    instructions=INSTRUCTIONS,
    tools=[find_companies, enrich_contact],
    hooks=[SessionBudget(costs=COSTS, budget=12)],
)

# The demo's window is one minute, in buckets of 10 seconds, so that you see the credits come back.
windowed_researcher = agents.Agent(
    model="mistral-large-4",
    name="windowed-lead-researcher",
    instructions=INSTRUCTIONS,
    tools=[find_companies, enrich_contact],
    hooks=[WindowBudget(costs=COSTS, budget=10, bucket_seconds=10)],
)
```

Each budget goes in `hooks=`. [Guardrails](/studio/agents/learn/agent/guardrails) are for safety checks,
and they run before every hook, so a call a guardrail refuses never reaches the meter and costs
nothing. Put the meter last in `hooks=`, so that no later hook refuses a call it already charged. A
charged call stays charged, also when a permission rule or an approval then refuses it, or when the
tool fails.

### 5. Run both budgets

```python title="usage_metering.py"
async def ask(session: agents.Session, message: str) -> None:
    print(f"> {message}")
    match await session.run(message):
        case agents.Completed(text=text):
            print(f"agent: {text}")
        case state:
            print(f"agent: {type(state).__name__}")

async def wait_for_the_window(seconds: float) -> None:
    await asyncio.sleep(seconds)

async def main() -> None:
    async with agents.local_runtime():  # at exit: every local session of the event loop stops
        print("=== one budget for the session: 12 credits")
        session = await researcher.start_session()
        await ask(session, "Find fintech companies, and give me the CTO of Northwind Payments.")
        await ask(session, "And the CTO of Fabrikam Ledger?")
        await ask(session, "And the CTO of Contoso Pay?")
        await session.cancel()

        print("=== a budget per window: 10 credits per minute")
        session = await windowed_researcher.start_session()
        await ask(session, "Give me the CTO of Northwind Payments.")
        await ask(session, "And the CTO of Fabrikam Ledger?")
        await ask(session, "And the CTO of Contoso Pay?")
        print("--- 70 seconds later")
        await wait_for_the_window(70)
        await ask(session, "Try Contoso Pay again.")
        await session.cancel()

    print(f"companies sent to the provider: {len(ENRICHED)}")

if __name__ == "__main__":
    asyncio.run(main())
```

`python usage_metering.py` prints each charge and refusal, each company sent to the provider and the
agent's answer to each turn:

```txt
=== one budget for the session: 12 credits
> Find fintech companies, and give me the CTO of Northwind Payments.
meter: charged 1 for client.find_companies, 1 of 12 spent
meter: charged 5 for client.enrich_contact, 6 of 12 spent
provider: enriched Northwind Payments
agent: Here are the fintech companies in the index: **Northwind Payments**, **Fabrikam Ledger**, and **Contoso Pay**. The CTO of **Northwind Payments** is **Ines Moreau** (ines.moreau@northwind.example).
> And the CTO of Fabrikam Ledger?
meter: charged 5 for client.enrich_contact, 11 of 12 spent
provider: enriched Fabrikam Ledger
agent: The CTO of **Fabrikam Ledger** is **Tomas Varga** (tomas@fabrikam.example).
> And the CTO of Contoso Pay?
meter: refused client.enrich_contact (5 credits), 11 of 12 spent
agent: I'm unable to look up the CTO of Contoso Pay — the enrichment lookup costs 5 credits and this session only has 1 credit remaining, so the budget is now spent. For reference, here's what we found earlier: Northwind Payments' CTO is Ines Moreau and Fabrikam Ledger's CTO is Tomas Varga.
=== a budget per window: 10 credits per minute
> Give me the CTO of Northwind Payments.
meter: charged 1 for client.find_companies, 1 of 10 in the window
meter: charged 5 for client.enrich_contact, 6 of 10 in the window
provider: enriched Northwind Payments
agent: The CTO of Northwind Payments is **Ines Moreau** (ines.moreau@northwind.example).
> And the CTO of Fabrikam Ledger?
meter: refused client.enrich_contact (5 credits), 6 of 10 in the window
agent: I don't have the CTO of Fabrikam Ledger yet — the lookup costs 5 credits and only 4 remain right now. Credits replenish within about a minute, so just ask me again in a minute and I'll get it for you.
> And the CTO of Contoso Pay?
meter: refused client.enrich_contact (5 credits), 6 of 10 in the window
agent: Still short on credits — the Contoso Pay lookup needs 5 credits and only 4 are available right now. Ask me again in about a minute when the credits have replenished, and I'll fetch the CTO right away.
--- 70 seconds later
> Try Contoso Pay again.
meter: charged 5 for client.enrich_contact, 5 of 10 in the window
provider: enriched Contoso Pay
agent: The CTO of Contoso Pay is **Lea Hoffmann** (l.hoffmann@contoso.example).
companies sent to the provider: 4
```

Each budget lasts as long as its session. To share one budget between sessions, such as one per
customer, keep the totals in your own database and have the hook update them in one atomic operation.

### 6. Test it without a model

A [scripted model](/studio/agents/reference/testing) replaces the real one, so the test needs no API
key and gives the same steps each time. The test replaces `agents.now` with a fake clock, so the
70 seconds pass at once. The second test makes 1,080 calls over three hours and checks that the
window still holds 7 numbers. The third test checks the edges: a charge 60 minutes old, a long idle
time and a clock that goes back. Put the test beside `usage_metering.py`:

```python title="test_usage_metering.py"
"""The test of the cookbook "Meter tool calls with a credit budget": a scripted model, no API key.

Run it beside usage_metering.py: pytest -o asyncio_mode=auto test_usage_metering.py
"""

from datetime import UTC, datetime, timedelta

import pytest
import usage_metering as example

from mistralai import agents

FIND = agents.testing.run_typescript('return await tools.client.find_companies({"sector": "fintech"});')
# A tool call and a hook context, to call a hook's pre_tool_call directly.
CALL = agents.hook.PreToolCall(
    tool_name="find_companies", tool_id="client.find_companies", tool_call_id="c", arguments={}, turn_id="t"
)
CTX = agents.HookCallbackContext(agents.CallbackSession(id="s", turn_id="t"))

def enrich(company: str) -> agents.testing.ToolCallStep:
    return agents.testing.run_typescript(f'return await tools.client.enrich_contact({{"company": "{company}"}});')

async def test_each_budget_refuses_the_call_it_cannot_pay(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    example.ENRICHED.clear()
    # A fake clock: the window's wait moves it forward at once.
    clock = [datetime(2026, 11, 6, 9, 0, 0, tzinfo=UTC)]
    monkeypatch.setattr(agents, "now", lambda: clock[0])

    async def wait_for_the_window(seconds: float) -> None:
        clock[0] += timedelta(seconds=seconds)

    monkeypatch.setattr(example, "wait_for_the_window", wait_for_the_window)
    session_model = agents.testing.ScriptedModel(
        [
            # Turn 1: 1 + 5 credits.
            FIND,
            enrich("Northwind Payments"),
            agents.testing.reply("Ines Moreau."),
            # Turn 2: 11 of 12 credits.
            enrich("Fabrikam Ledger"),
            agents.testing.reply("Tomas Varga."),
            # Turn 3: 5 more would make 16 of 12, so the call is refused.
            enrich("Contoso Pay"),
            agents.testing.reply("The budget is spent."),
        ]
    )
    window_model = agents.testing.ScriptedModel(
        [
            # Turn 1: 1 + 5 credits in the window.
            FIND,
            enrich("Northwind Payments"),
            agents.testing.reply("Ines Moreau."),
            # Turns 2 and 3: 5 more would make 11 of 10, so both calls are refused.
            enrich("Fabrikam Ledger"),
            agents.testing.reply("Ask again later."),
            enrich("Contoso Pay"),
            agents.testing.reply("Ask again later."),
            # 70 seconds later the credits left the window, so the call runs.
            enrich("Contoso Pay"),
            agents.testing.reply("Lea Hoffmann."),
        ]
    )
    monkeypatch.setattr(example, "researcher", example.researcher.override(model=session_model))
    monkeypatch.setattr(example, "windowed_researcher", example.windowed_researcher.override(model=window_model))

    await example.main()

    session_model.assert_consumed()
    window_model.assert_consumed()
    assert example.ENRICHED == ["Northwind Payments", "Fabrikam Ledger", "Northwind Payments", "Contoso Pay"]
    out = capsys.readouterr().out
    assert out.count("meter: refused") == 3
    assert "meter: refused client.enrich_contact (5 credits), 11 of 12 spent" in out
    window, later = out.split("--- 70 seconds later")
    assert window.count("meter: refused client.enrich_contact (5 credits), 6 of 10 in the window") == 2
    assert "meter: charged 5 for client.enrich_contact, 5 of 10 in the window" in later

async def test_the_window_keeps_one_number_per_bucket(monkeypatch: pytest.MonkeyPatch) -> None:
    clock = [datetime(2026, 11, 6, 9, 0, 0, tzinfo=UTC)]
    monkeypatch.setattr(agents, "now", lambda: clock[0])
    meter = example.WindowBudget(costs={"client.find_companies": 1}, budget=1_000)
    for _ in range(1_080):  # a call every 10 seconds for 3 hours
        assert await meter.pre_tool_call(CTX, CALL) is None
        clock[0] += timedelta(seconds=10)

    assert len(meter.spent) == 7  # still 7 numbers after 1,080 calls
    assert sum(meter.spent) == 420  # the bucket of now and the 6 before it: 7 buckets of 60 calls

async def test_the_window_holds_at_most_the_budget_in_any_hour(monkeypatch: pytest.MonkeyPatch) -> None:
    clock = [datetime(2026, 11, 6, 9, 0, 0, tzinfo=UTC)]
    monkeypatch.setattr(agents, "now", lambda: clock[0])
    meter = example.WindowBudget(costs={"client.find_companies": 5}, budget=10)

    async def call_at(hour: int, minute: int, second: int = 0) -> object:
        clock[0] = clock[0].replace(hour=hour, minute=minute, second=second)
        return await meter.pre_tool_call(CTX, CALL)

    # The edge: a charge stays in the window for at least 60 minutes.
    assert await call_at(9, 9, 59) is None  # 5 of 10, in the 9:00 bucket
    assert await call_at(9, 55) is None  # 10 of 10
    assert await call_at(10, 9, 59) is not None  # exactly 60 minutes after the first charge: refused
    assert await call_at(10, 10) is None  # the 9:00 bucket left the window: 10 of 10 again
    # A long idle time empties the whole ring.
    assert await call_at(15, 0) is None
    assert sum(meter.spent) == 5
    # A clock that goes back frees no credits: the charge goes into the newest bucket.
    assert await call_at(14, 0) is None
    assert sum(meter.spent) == 10
    assert await call_at(14, 30) is not None
    # A tool that costs more than the whole budget never runs, and the reason says so.
    meter.budget = 4
    refusal = await call_at(20, 0)
    assert refusal is not None
    assert "more than the whole budget" in refusal.message
```

With `pytest` and `pytest-asyncio` installed, run it:

```bash
pytest -o asyncio_mode=auto test_usage_metering.py
```

### Next

- [Guardrails](/studio/agents/learn/agent/guardrails): block a tool call your policy forbids, before any
  hook runs.
- [Stop an agent that repeats itself](/studio/agents/examples/cookbooks/loop-breaker): counts in fields that reset at each turn.
- [`agents.Hook`](/studio/agents/reference/hooks-and-contexts#hook) in the SDK reference: fields and
  private attributes.
