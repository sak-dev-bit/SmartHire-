# Stage 1: Build the application
FROM node:20-alpine AS builder

WORKDIR /app

# Copy package descriptors first to cache NPM install layer
COPY package.json ./

# Install all dependencies (including dev tools for Nest build)
RUN npm install

# Copy application source code
COPY . .

# Compile TypeScript to dist directory
RUN npm run build

# Stage 2: Production runtime image
FROM node:20-alpine

WORKDIR /app

# Copy only the compiled output and node_modules from the builder stage
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY package.json ./

# Expose backend API port
EXPOSE 3000

# Start the application
CMD ["node", "dist/main.js"]
