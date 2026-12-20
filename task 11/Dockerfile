FROM node:20-alpine

WORKDIR /app

COPY app.js .

ARG APP_VERSION=1.0.0
ENV APP_VERSION=${APP_VERSION}

EXPOSE 3000

USER node

CMD ["node", "app.js"]