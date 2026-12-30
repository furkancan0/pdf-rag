# Local Kubernetes (k3d, CPU only)

Needs Docker (about 12 GB RAM and 40 GB free disk), k3d and kubectl. Run from the project root.

    docker compose down
    cp k8s/secret.env.example k8s/secret.env     # set a password (letters and numbers), never commit it
    k3d cluster create rag -p "127.0.0.1:8080:80@loadbalancer"
    docker build -t pdf-rag:1.0 .
    docker build -t pdf-rag-web:1.0 web
    k3d image import pdf-rag:1.0 pdf-rag-web:1.0 -c rag
    kubectl apply -k k8s
    kubectl -n rag get pods -w

Open http://localhost:8080 once the pods are Running and `ollama-pull` is Completed.

## Debugging
    kubectl -n rag logs deploy/api
    kubectl -n rag logs deploy/worker
    kubectl -n rag describe pod -l app=ollama
    kubectl -n rag delete pod -l app=api          # watch it come back

## After a code change
Rebuild, import again, then `kubectl -n rag rollout restart deploy/api deploy/worker`.

## Remove everything
    k3d cluster delete rag

## Limits
Single node, one replica each, no authentication or TLS, no monitoring. The worker has no liveness probe.
The database is separate from the Docker Compose one, so upload PDFs again.
