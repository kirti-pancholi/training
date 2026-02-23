import pulumi
from pulumi_kubernetes.apps.v1 import Deployment
from pulumi_kubernetes.core.v1 import Service

app_labels = {"app": "nginx"}

# Deployment
nginx_dep = Deployment(
    "nginx-deployment",
    spec={
        "replicas": 1,
        "selector": {"matchLabels": app_labels},
        "template": {
            "metadata": {"labels": app_labels},
            "spec": {
                "containers": [{
                    "name": "nginx",
                    "image": "nginx:latest",
                    "ports": [{"containerPort": 80}],
                }]
            },
        },
    },
)

# Service
nginx_svc = Service(
    "nginx-service",
    spec={
        "type": "NodePort",   
        "selector": app_labels,
        "ports": [{
            "port": 80,
            "targetPort": 80,
            "nodePort": 30015
        }],
    },
)

pulumi.export("service_ip", nginx_svc.status.apply(
    lambda s: s.load_balancer.ingress[0].ip if s.load_balancer and s.load_balancer.ingress else None
))