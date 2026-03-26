# app/services/k8s_client.py
from kubernetes import client, config
from typing import List, Dict, Optional
import os


class K8sClient:
    """
    OpsMind Kubernetes Client
    Handles interaction with K8s cluster
    """

    def __init__(self, kubeconfig_path: Optional[str] = None):
        """
        Initialize Kubernetes client
        If kubeconfig_path is None, try in-cluster config
        """
        if kubeconfig_path and os.path.exists(kubeconfig_path):
            config.load_kube_config(config_file=kubeconfig_path)
        else:
            try:
                config.load_incluster_config()  # for running inside cluster
            except:
                # fallback to default kubeconfig
                config.load_kube_config()

        self.core_v1 = client.CoreV1Api()
        self.apps_v1 = client.AppsV1Api()

    def list_pods(self, namespace: str = "default") -> List[Dict]:
        """
        List all pods in a namespace
        """
        pods = self.core_v1.list_namespaced_pod(namespace)
        result = []
        for pod in pods.items:
            result.append({
                "name": pod.metadata.name,
                "status": pod.status.phase,
                "node": pod.spec.node_name,
                "containers": [c.name for c in pod.spec.containers]
            })
        return result

    def list_deployments(self, namespace: str = "default") -> List[Dict]:
        """
        List all deployments in a namespace
        """
        deployments = self.apps_v1.list_namespaced_deployment(namespace)
        result = []
        for dep in deployments.items:
            result.append({
                "name": dep.metadata.name,
                "replicas": dep.spec.replicas,
                "available_replicas": dep.status.available_replicas or 0
            })
        return result

    def get_pod_logs(self, pod_name: str, namespace: str = "default", container: Optional[str] = None,
                     tail_lines: int = 100) -> str:
        """
        Get logs from a pod (optional: specific container)
        """
        return self.core_v1.read_namespaced_pod_log(
            name=pod_name,
            namespace=namespace,
            container=container,
            tail_lines=tail_lines
        )

    def get_node_metrics(self):
        """
        Placeholder: integrate with metrics-server or Prometheus later
        """
        # TODO: implement resource metrics collection
        return {}


# -------------------------
# Example usage (for testing)
# -------------------------
if __name__ == "__main__":
    k8s = K8sClient()
    print("Pods:", k8s.list_pods())
    print("Deployments:", k8s.list_deployments())