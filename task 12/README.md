TASK-12: CI Pipeline
GOAL: Automate Docker image building and publishing using GitHub Actions.
-------------------------------------------------------------------------
1. Create a GitHub Actions workflow to automate the Docker build.
2. On a pull request to `main`, automatically build the Docker image.
3. On a push to `main`, build and push the image to GitHub Container Registry (GHCR).
4. Store registry authentication securely using GitHub Actions secrets and permissions.
5. Make one workflow run fail intentionally, then fix it.
----------------------------------------------------------------
HAND IN:The workflow file, a link to a successful GitHub Actions run, and the registry link.
----------------------------------------------------------------
GITHUB REPOSITORY LINK: 
https://github.com/Shahi-sha/Docker-practice
WORKFLOW FILE:
`.github/workflows/ci-pipeline.yml`
REGISTRY LINK:
https://github.com/users/Shahi-sha/packages
----------------------------------------------------------------
STEPS:
-----------------------------------------------------------------
1. Created a simple Flask application using `app.py` with a home route (`/`) and health-check route (`/health`).
2. Created `requirements.txt` containing Flask as the application dependency.
3. Created a Dockerfile using `python:3.12-slim` as the base image.
4. Built and tested the Docker image locally.
5. Created a GitHub Actions workflow named `Task 12 CI Pipeline`.
6. Configured the workflow to run automatically on pull requests targeting `main` and pushes to `main`.
7. Configured GitHub Actions permissions with `contents: read` and `packages: write`.
8. Used Docker Buildx to prepare the Docker build environment.
9. Configured the image name as `ghcr.io/shahi-sha/docker-practice`.
10. Used GitHub's built-in `GITHUB_TOKEN` to authenticate with GitHub Container Registry on pushes to `main`.
11. Configured the workflow to build the Docker image using `./Task 12` as the build context and `./Task 12/Dockerfile` as the Dockerfile.
12. Configured two image tags: `latest` and the Git commit ID (`${{ github.sha }}`).
13. Configured the workflow to build the image without publishing it on pull requests.
14. Configured the workflow to build and publish the image to GHCR on pushes to `main`.
15. Verified that the initial GitHub Actions workflow completed successfully.
16. Created a separate branch named `test-failure` to test workflow failure.
17. Added an intentional failure step using `run: exit 1`.
18. Updated the workflow trigger to run on pushes to `test-failure`.
19. Pushed the test branch and verified that GitHub Actions failed intentionally.
20. Removed the intentional failure step and restored the normal workflow trigger.
21. Committed and pushed the corrected workflow to `test-failure`.
22. Merged the corrected branch into `main` locally and pushed the updated `main` branch to GitHub.

-------------------------------------------------------
COMMANDS USED:
------------------------------------------------------------------------------------------------------
1. git switch -c test-failure = creates and switches to the test branch.
2. git status = checks the working tree status.
3. git add .github/workflows/ci-pipeline.yml = stages the workflow file.
4. git commit -m "Test intentional CI pipeline failure" = commits the intentional failure change.
5. git push origin test-failure = pushes the test branch to GitHub.
6. git switch main = switches to the main branch.
7. git merge test-failure = merges the corrected workflow into main.
8. git push origin main = pushes the updated main branch to GitHub.
-------------------------------------------------------
INTENTIONAL FAILURE TEST:
-------------------------------------------------------------
1. Created the `test-failure` branch.
2. Added the following step to the workflow:
yaml:
- name: Intentional failure test
  run: exit 1
3. Pushed the test branch to GitHub.
4. Verified the failed workflow run.
-----------------------------------
FIX:
----------------------------------------
1. Removed the intentional failure step.
2. Removed `test-failure` from the push trigger.
3. Restored the normal workflow configuration.
4. Committed the corrected workflow.
5. Merged the corrected branch into `main` and pushed it to GitHub.
-------------------------------------------------------
