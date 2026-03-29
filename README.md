# KEDA Redis Autoscaling Demo

Event-driven autoscaling on Kubernetes using KEDA and Redis as the message queue trigger.

## Stack
- MicroK8s (Kubernetes)
- Redis (message queue)
- Python Flask worker (consumer)
- KEDA (autoscaler)

## How it works
Push jobs into a Redis LIST → KEDA watches queue depth → scales worker pods 0 → N → 0

## Manifests
- `redis.yaml` — Redis Deployment + PVC + Service
- `worker.yaml` — Flask worker Deployment (starts at 0 replicas)
- `flask-worker-scaledobject.yaml` — KEDA ScaledObject

## Quick start
```bash
kubectl apply -f redis.yaml
kubectl apply -f worker.yaml
kubectl apply -f flask-worker-scaledobject.yaml

# Push jobs and watch scaling
kubectl exec -n keda-demo -it deploy/redis -- redis-cli
LPUSH job-queue job-1 job-2 job-3 job-4 job-5
```
