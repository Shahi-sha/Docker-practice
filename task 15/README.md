Task 15 : Move to Kubernetes 
----------------------------------------------------------
Goal: See how a Compose app becomes Kubernetes objects.
-----------------------------------------------------------
1. Start a local cluster with kind or minikube and load your image.
2. Write a Deployment and a Service. Put settings in a ConfigMap and add a readiness probe.
3. Scale to 3 replicas and read a pod's logs.
4. List what changed compared to Compose (ports, config, volumes, health checks).
----------------------------------------------------------
Hand in: The YAML files and a short comparison table.
---------------------------------------------------------
STEPS:
1. Created a local Kubernetes cluster using kind.
2. Built the Flask Docker image.
3. Loaded the image into the kind cluster.
4. Created Kubernetes YAML files.
5. Created ConfigMap and Secret.
6. Deployed PostgreSQL with persistent storage.
7. Deployed Redis.
8. Deployed Flask application.
9. Created a Kubernetes Service.
10. Scaled Flask to three replicas.
11. Checked pod logs using kubectl logs.
12. Tested the application in a browser.
13. Verified database connectivity and pod health.
14. Tested Kubernetes self-healing.
-------------------------------------------------------------
COMMANDS USED:
1. winget install -e --id Kubernetes.kubectl =installing kubectl for kubernetes
2. kubectl version --client = verifies the installation version of kubectl 
3. winget install Kubernetes.kind = installation command for kind
4. kind version = verifying the installation and version of kind 
5. kind create cluster --name task15 --config kind-config.yaml = creation of cluster 
6. kubectl cluster-info = displays where my kubernetes control plane is running
7. kubectl get nodes = gives the details of my node
8. docker build -t task15-app:1.0 . =building a docker image using docker file
9. docker images = displays the details of my built docker image
10. kind load docker-image task15-app:1.0 --name task15 = loading docker image to my kind
11. kubectl apply -f 01-config.yaml = applying configmap and secret
12. kubectl apply -f 02-database.yaml = deploying our postgresqldatabase
13.  kubectl get pods = to check the status of my pod (wait untill PostgreSQL become ready)
14. kubectl apply -f 03-redis.yaml = deploying redis
15. kubectl get pods = to check the status of redis 
16. kubectl apply -f 04-app.yaml = deploying flask application
17. kubectl apply -f 05-app-service.yaml = creating a flask services
------------------------------------------------------------------
Scaling upto three replicas 
COMMANDS USED:
1. kubectl scale deployment flask-app --replicas=3 = scaling the pods to 3
2. kubectl get pods = it shows 3 pods of my flask app
3. kubectl get deployment flask-app = check the deployment of my flask app
4. kubectl logs flask-app-68464cf57-2htmf = checks the log of my 1st flask replica
-----------------------------------------------------------------------------------
TESTING MY POD: [Kubernetes automatically creates a replacement pod because the Deployment still requires three replicas.]
COMMANDS USED:
1. kubectl delete pod flask-app-68464cf57-2htmf  = deleting a pod 
[suddenly the kubernets creates a pod because the desired count is 3]
2. kubectl get pods -w = displays the replaced pod ["flask-app-68464cf57-tfkqr   1/1     Running   0          76s"]

