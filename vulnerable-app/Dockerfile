FROM node:20-alpine

# This container is the victim machine.
# It runs a small web app that receives requests and writes security-relevant logs.

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

RUN mkdir -p /app/logs

EXPOSE 3000

CMD ["npm", "start"]
