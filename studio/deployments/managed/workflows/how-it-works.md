# How it works

Source: /studio/deployments/managed/workflows/how-it-works

> What Mistral Cloud does to your worker container: service account, Dockerfile entrypoint, and injected environment variables.

A managed deployment does three things behind the scenes: it authenticates your worker without an API key, it builds your repository into an image it runs as-is, and it injects the connection settings into the container.

### Service account authentication

Each managed deployment runs under its own [service account](/admin/identity-access/service-accounts). No API key is provisioned for the worker.

The platform mounts a rotating service-account token into the container as a file, and sets `MISTRAL_SA_TOKEN_PATH` to its location. The Workflows SDK reads the token from that file and picks up every rotation on its own. Your code does not handle credentials.

> **Warning:**
>
> The worker image must install `mistralai-workflows` **3.10 or later**. Earlier versions cannot read service-account tokens, so the worker cannot authenticate.

To restrict which users and service accounts can register workflows in this deployment, harden it — see [Hardened deployments](/studio/deployments/self-hosted/hardened-workflows).

### Repository requirements

Mistral Cloud clones the repository, builds a Docker image, and runs the image as-is. There is no `entrypoint` setting: the image's `ENTRYPOINT`/`CMD` must start the worker. The scaffold's `deploy/docker/Dockerfile.worker` does this with a `CMD` that runs `python -m worker.entrypoints.worker`. The console's create dialog also includes an example Dockerfile to start from.

The `Dockerfile` is read from the top of the build context by default. The scaffold already declares its own path, `deploy/docker/Dockerfile.worker`, in the generated `mistral.json`, and `mistral apps deploy` builds from it. When you create the deployment in Studio instead, set the Dockerfile path if the file is nested or named differently, and the build directory if the worker lives in a subdirectory — everything the `Dockerfile` copies must be inside it.

### Region

When you create a managed deployment, the Mistral Cloud worker runs in the `nl-north-1` region, located in the Netherlands.

### Environment variables

The platform injects everything the worker needs to connect: `DEPLOYMENT_NAME`, `SERVER_URL`, and the service-account token file behind `MISTRAL_SA_TOKEN_PATH`. How the image installs dependencies is up to your `Dockerfile` — the container command only has to start the worker.

### Test a worker image locally

To reproduce a failed build on your machine, build and run the worker image with the same build context and `Dockerfile` as the deployment. Most build failures are plain Docker build or startup failures.

> **Warning:**
>
> Use a `DEPLOYMENT_NAME` different from your live deployment. With `MISTRAL_API_KEY` set, the local worker connects to `https://api.mistral.ai` and registers its workflows. A local worker with the same name as the live deployment receives executions meant for the live deployment.

Run the following commands from the top of the build context. `MISTRAL_API_KEY` is passed through from your shell:

```bash
docker build -t my-worker .   # run from build_directory if the worker is in a subdirectory
docker run --rm \
  -e MISTRAL_API_KEY \
  -e DEPLOYMENT_NAME=my-worker-local \
  my-worker
```

For a project scaffolded by the Mistral CLI, the `Dockerfile` is at `deploy/docker/Dockerfile.worker`. Pass its path with `-f`:

```bash
docker build -f deploy/docker/Dockerfile.worker -t my-worker .
```
