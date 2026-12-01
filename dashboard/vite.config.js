import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  test: {
    exclude: ['e2e/**', 'node_modules/**'],
    environment: 'jsdom',            // a fake browser DOM for the tests
    setupFiles: './src/setupTests.js',
  },
})
