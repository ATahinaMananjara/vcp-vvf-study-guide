# Kubernetes workshop

[[Study dashboard]] · Week 4 · Work through one section per day using the same application.

## Day 1 · Read the YAML

YAML uses indentation for nesting. A dash introduces a list member. The API version identifies the schema, kind identifies the resource, metadata names it and spec describes the target. The status returned by a controller reports observation. A container image supplies the application filesystem and starting process. A registry hosts versions. A tag is a name that can move, while a digest identifies exact content.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: catalog
  namespace: training
spec:
  replicas: 3
  selector:
    matchLabels:
      app: catalog
  template:
    metadata:
      labels:
        app: catalog
    spec:
      containers:
        - name: web
          image: nginx:1.27
          ports:
            - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: front
  namespace: training
spec:
  selector:
    app: catalog
  ports:
    - port: 8080
      targetPort: 80
```

Read this as an example, without deploying it. Circle the label in three places. Predict what changes when the Service selector alone becomes app: shop. Compare a replacement pod with a replacement VM.

> [!success]- Expected observation
> The Deployment can still maintain three pods, but the Service finds none of them. A normal ClusterIP Service publishes port 8080 inside the cluster and forwards to matching ready pods on port 80. Pod recreation does not itself request another VM.

## Day 2 · Trace two networks

| Object | Exercise value |
|---|---|
| API endpoint | 192.0.2.70 |
| Management backends | 192.0.2.11–13 |
| Workers | 192.0.2.140–142 |
| Service ClusterIP | 10.96.0.42 |
| Pod network | 10.244.0.0/16 |

Draw administrator → API endpoint → control plane separately from application client → Service → ready endpoint. ClusterIP is normally internal. A LoadBalancer Service requests an external endpoint from the configured provider. Ingress uses an installed controller to apply HTTP routing rules. A single reachable node establishes neither path.

## Day 3 · Trace storage and rights

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: catalog-data
  namespace: training
spec:
  accessModes: [ReadWriteOnce]
  storageClassName: gold
  resources:
    requests:
      storage: 20Gi
```

A claim requests storage. A provisioner can create backing storage through the Container Storage Interface (CSI). The claim binds to a persistent volume. A pod must reference the claim and mount it before the application uses it. ReadWriteOnce permits read-write mounting from one node, potentially by multiple pods on that node.

Case A has no gold class. Case B has gold with delayed binding and no consuming pod. Case C is bound but the application writes to a temporary directory. Write a different remedy for each.

> [!success]- Compare
> A needs an approved available class. B may be waiting for the scheduler to select a consumer node. C requires a correct mount and application path. Recreating the claim can risk existing data.

## Day 4 · Inspect the right context

These are standard Kubernetes client commands, independent of ESXi versions. Use an authorized workload context and substitute an existing namespace and object. In a paper lab use the fixture below.

```sh
kubectl config current-context
kubectl auth can-i list pods -n training
kubectl get deployments,pods,svc,pvc -n training
kubectl get endpointslices -n training
kubectl describe deployment catalog -n training
kubectl get events -n training --sort-by=.metadata.creationTimestamp
```

| Observation | First investigation |
|---|---|
| Forbidden | Identity, namespace, resource and verb |
| Pending with insufficient CPU | Requests, allocatable capacity and placement |
| ImagePullBackOff | Image name, registry path, reachability and pull credentials |
| CrashLoopBackOff | Previous termination, startup settings and application logs |
| Running, readiness false | Probe endpoint, dependency and initialization |
| Bound claim, volume mount failure | Attachment, node state and volume events |

Select three rows. For each, specify a confirming observation and one change that would be premature. Then switch to a paper Supervisor context. List the infrastructure resources you would look for there. Workload pods live behind a separate API.

## Day 5 · Operate VKS

Compare a core networking or storage capability with an optional compatible service such as a registry where supported. Check the installed catalog rather than assuming availability. In a permitted Supervisor context use `kubectl api-resources` and `kubectl explain` with a discovered resource. Inspect its served API version before selecting a cluster example. A legacy manifest may use a different schema.

Plan a new workload cluster in this order.

1. Choose a namespace with a permitted group, capacity, image source and storage policy.
2. Select a supported release and cluster class for the installed VKS version. Choose control-plane and worker sizes, network ranges and storage.
3. Review the requested machine count and any temporary replacement capacity. Submit only within an authorized sandbox. Track reconciliation conditions, machine readiness and events.
4. Use the workload context to confirm node readiness and a disposable consumer deployment. Verify Service endpoints and storage binding separately.
5. For an upgrade check release adjacency, disruption budgets, capacity and rollback support. Stop if replacement workers are not ready. Do not assume a downgrade is supported.

**Proof of learning** — Diagnose a failed API connection, an authorized but rejected worker request and an application with no Service endpoints. For each, name the control plane you would query first.

[Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [Services](https://kubernetes.io/docs/concepts/services-networking/service/) · [Persistent volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/) · [VMware Kubernetes platform](https://blogs.vmware.com/cloud-foundation/2025/06/17/kubernetes-on-vmware-cloud-foundation-9-0-a-single-platform-for-all-workloads/)
