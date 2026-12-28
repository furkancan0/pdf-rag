import react from "@vitejs/plugin-react";
export default { plugins: [react()], server: { proxy: { "/api": {
  target: process.env.API_URL || "http://localhost:8000", rewrite: p => p.replace(/^\/api/, "") } } } };
