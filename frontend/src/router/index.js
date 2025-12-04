import { createRouter, createWebHistory } from "vue-router";
import LeadsView from "../views/LeadsView.vue";
import LoginView from "../views/LoginView.vue";
import { useAuthStore } from "../stores/auth";
import LeadDetailView from "../views/LeadDetailView.vue";
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/",
      name: "home",
      component: LeadsView,
      meta: { requiresAuth: true },
    },
    {
      path: "/leads/:id",
      name: "lead-detail",
      component: LeadDetailView,
      meta: { requiresAuth: true },
    },
    {
      path: "/login",
      name: "login",
      component: LoginView,
    },
  ],
});

// Navigation Guard
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore();
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next("/login");
  } else {
    next();
  }
});

export default router;
