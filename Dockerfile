FROM python:3.12-slim AS fastapi-backend
WORKDIR /usr/local/app
COPY requirements.txt ./
RUN pip install -r requirements.txt 

FROM node:24 AS react-dashboard
WORKDIR /usr/local/app
COPY dashboard/package.json dashboard/package-lock.json ./
# `npm ci` reads the 2 package files and installs the packages they list 
# into a new `node_modules` folder 
RUN npm ci 
# `index.html` - entry point the browser loads first 
# `vite.config.js` - holds Vite's settings , and `npm run build` reads it
COPY dashboard/index.html dashboard/vite.config.js ./
COPY dashboard/src ./src
# puts all the static files that the browser needs to build the dashboard 
# (html, js, css) into dist/ at /usr/local/app/dist 
RUN npm run build

FROM fastapi-backend AS final
WORKDIR /usr/local/app
COPY data_loading/ ./data_loading
COPY engine/ ./engine
COPY  main.py ./
COPY  metrics/ ./metrics
COPY  strategies/ ./strategies
COPY  api/ ./api
COPY  migrations/ ./migrations
COPY alembic.ini ./
COPY --from=react-dashboard /usr/local/app/dist ./dist
EXPOSE 8000
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]