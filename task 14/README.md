 Task 14 : Docker Logs and Disk Clean-up
-----------------------------------------------
Goal: Stop containers from filling the disk.
--------------------------------------------------
1. Make a container produce lots of logs.
2. Check usage with docker system df and find the biggest logs and images.
3. Set log rotation (max-size and max-file).
4. Clean up unused images and volumes. Write what each prune command deletes before you run it.
--------------------------------------------------------------
Hand in: The logging config and your clean-up notes.
--------------------------------------------------------------
Log Configuration
---------------------------------------------------------------
- Logging driver: json-file
- Maximum log file size: 1 MB
- Maximum number of log files: 3
----------------------------------------------
 Before Cleanup
-----------------------------------------
Command: docker system df
- Images: 177.5 MB
- Containers: 86.02 KB
- Local Volumes: 0 MB
- Build Cache: 177.5 MB
- Reclaimable build cache: 33.12 KB
---------------------------------------
 Docker Cleanup Commands
--------------------------------------
1. docker builder prune = Removes unused build cache.
2. docker container prune = Removes stopped containers.
3. docker image prune = Removes dangling images.
4. docker network prune = Removes unused networks.
5. docker volume ls = Checks existing volumes.
-----------------------------------------------------
Final Verification
--------------------------------------------------
Commands:
- docker system df
- docker ps

RESULT:
---------------------------------------------------------
Successfully generated Docker logs,
configured log rotation using max-size and
max-file, inspected disk usage and cleaned
unused Docker resources.
