FROM node:22-bookworm-slim
WORKDIR /app
COPY frontend/package*.json ./
RUN npm ci --no-audit
COPY frontend/ ./
RUN npm run build && mkdir -p node_modules/.vite node_modules/.vite-temp && chown node:node node_modules/.vite node_modules/.vite-temp
USER node
CMD ["npm","run","dev","--","--host","0.0.0.0"]
