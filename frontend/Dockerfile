# Use the official Node.js image (lightweight Alpine version)
FROM node:lts-alpine

# Set working directory
WORKDIR /app

# Copy package.json and package-lock.json first (for better caching)
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the frontend code
COPY . .

# Expose the port Vite runs on
EXPOSE 5173

# Start the app with --host so it's accessible outside the container
CMD ["npm", "run", "dev", "--", "--host"]
