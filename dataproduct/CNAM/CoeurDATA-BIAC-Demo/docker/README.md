# erasme-5m-loader — build & deploy sequence (EKS)

This folder documents, at a high level, how `cnam-erasme-5m-loader.py` would
be containerized and run as a one-shot Kubernetes Job on an AWS EKS cluster.

**These commands are not executed by this repo or by any automation here.**
Nothing in this folder should be run until the actual target EKS namespace
and ECR repository are confirmed by a human. This README documents the
sequence — it does not perform it.

## Files in this folder

| File | Purpose |
|---|---|
| `Dockerfile` | Builds the loader image (`python:3.11-slim` + pinned deps). |
| `k8s-secret-template.yaml` | Placeholder Secret manifest — fill via `kubectl create secret` or a secrets-manager integration, never by editing and committing real values. |
| `k8s-job-erasme-5m-loader.yaml` | Kubernetes Job that runs the loader once against the injected Secret. |

## Sequence (high level)

1. **Build the image locally**
   ```
   docker build -t erasme-5m-loader:local .
   ```

2. **Tag for ECR** (replace with the real registry/repo/tag once confirmed)
   ```
   docker tag erasme-5m-loader:local <ECR_REGISTRY>/<REPO_NAME>:<TAG>
   ```

3. **Authenticate to ECR**
   ```
   aws ecr get-login-password --region <AWS_REGION> \
     | docker login --username AWS --password-stdin <ECR_REGISTRY>
   ```

4. **Push the image**
   ```
   docker push <ECR_REGISTRY>/<REPO_NAME>:<TAG>
   ```

5. **Create the namespace (if it doesn't exist yet)**
   ```
   kubectl create namespace cnam-coeurdata
   ```

6. **Create the Secret** from the template — real values supplied on the
   command line or via a secrets-manager integration, never committed:
   ```
   kubectl create secret generic erasme-5m-loader-secrets \
     --namespace cnam-coeurdata \
     --from-literal=SB_HOST='...' \
     --from-literal=SB_PORT='...' \
     --from-literal=SB_USER='...' \
     --from-literal=SB_PASSWORD='...' \
     --from-literal=ERASME_ASSMAC_KEY='...'
   ```

7. **Fill in the image reference** in `k8s-job-erasme-5m-loader.yaml`
   (replace `<ECR_REGISTRY>/<REPO_NAME>:<TAG>` with the value from step 2),
   and confirm the `namespace:` value matches the real target.

8. **Apply the Job**
   ```
   kubectl apply -f k8s-job-erasme-5m-loader.yaml
   ```

9. **Follow progress**
   ```
   kubectl logs -f job/erasme-5m-loader -n cnam-coeurdata
   ```

10. **Clean up once done** (Jobs and their pods are not auto-removed)
    ```
    kubectl delete job erasme-5m-loader -n cnam-coeurdata
    ```

## Notes

- `backoffLimit: 2` / `restartPolicy: Never` — a failed run retries at most
  twice before the Job is marked failed; a generate+load job that fails
  mid-way should be inspected (partial writes into the Iceberg schema), not
  blindly retried more than that.
- Resource requests/limits (1-2 vCPU, 2-4Gi memory) are sized for a
  single-pod pandas/faker generation + batched Trino insert of 5M rows —
  see the summary handed back with this task for the full reasoning.
- If the target EKS cluster uses IRSA / pod identity for AWS access instead
  of static credentials, that is out of scope for this Secret (it only
  covers Trino/pga connection details and the encryption key).
