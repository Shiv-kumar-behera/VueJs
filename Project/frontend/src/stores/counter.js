import { ref, computed } from 'vue';
import { defineStore } from 'pinia';

export const useUserStore = defineStore('user', () => {
  const token = ref(null);

  const storedToken = localStorage.getItem('user-token')
  const sessionToken = sessionStorage.getItem('user-token')
  if (sessionToken) {
    token.value = sessionToken
  } else if (storedToken) {
    token.value = storedToken
  }

  const isLoggedIn = computed(() => !!token.value);

  function login(userToken, remember = false) {
    token.value = userToken;
    if (remember){
      localStorage.setItem('user-token', userToken);
    } else {
      sessionStorage.setItem('user-token', userToken)
    }
  }

  function logout() {
    token.value = null;
    localStorage.removeItem('user-token')
    sessionStorage.removeItem('user-token');
  }

  return { token, isLoggedIn, login, logout };
});