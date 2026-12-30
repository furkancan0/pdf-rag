# Start here

## Part 1: Docker Compose
    cp .env.example .env
    docker compose up -d --build
    docker compose ps -a

The first start is slow because models download. `ollama-pull` should show `Exited (0)`.
Open http://localhost:5173, upload a PDF on the Documents page, wait for "indexed", then ask a question.

If something fails: `docker compose logs --tail 50 api worker`

## Part 2: Kubernetes (Docker Desktop)
1. Stop Part 1: `docker compose down`
2. Docker Desktop > Settings > Kubernetes > enable, and choose **Kubeadm**.
3. Run `kubectl config use-context docker-desktop`, then `kubectl get nodes`. Wait for `Ready`.
4. `cp k8s/secret.env.example k8s/secret.env`, then change the password (letters and numbers).
5. Build and deploy:

        docker build -t pdf-rag:1.0 .
        docker build -t pdf-rag-web:1.0 web
        kubectl apply -k k8s
        kubectl -n rag get pods -w

6. When pods are Running and `ollama-pull` is Completed, press Ctrl+C, then:

        kubectl -n rag port-forward svc/web 8080:80

Open http://localhost:8080 and upload the PDF again (this is a new database).

If something fails:

    kubectl -n rag get pods
    kubectl -n rag describe pod <pod-name>
    kubectl -n rag logs <pod-name>

Remove the deployment, including its data: `kubectl delete namespace rag`
