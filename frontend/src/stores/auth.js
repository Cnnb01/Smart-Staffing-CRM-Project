import { defineStore } from "pinia";
import axios from "axios";
import router from "../router";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    token: localStorage.getItem("access_token") || null,
    user: null,
  }),
  getters: {
    isAuthenticated: (state) => !!state.token,
  },
  actions: {
    async login(username, password) {
      try {
        // Post to the Django URL we just made
        const response = await axios.post("http://localhost:8000/api/token/", {
          username,
          password,
        });

        // Save token to storage so it survives refresh
        this.token = response.data.access;
        localStorage.setItem("access_token", this.token);

        // Redirect to dashboard
        router.push("/");
      } catch (error) {
        console.error("Login failed:", error);
        throw error; // Let the component handle the UI error
      }
    },
    logout() {
      this.token = null;
      localStorage.removeItem("access_token");
      router.push("/login");
    },
  },
});
