<script setup>
import { user } from '@/utils/constants';
import { ref } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';
import { useUserStore } from '@/stores/counter';

const username = ref('');
const password = ref('');
const router = useRouter();
const loading = ref(false);
const usernameError = ref("");
const passwordError = ref("");
const rememberMe = ref(false);
const error = ref("");
const { login } = useUserStore()

const Login = async () => {
    if (loading.value) return;
    loading.value = true;
    error.value = "";
    usernameError.value = "";
    passwordError.value = "";
    try {
        const res = await axios.post(`${user}/login`, { username: username.value, password: password.value });
        if (res && res.data) {
            login(res.data.token, rememberMe)
            router.push('/create-post');
        } else {
            error.value = "Invalid response from server.";
        }
    } catch (err) {
        console.error(err);
        if (err.response && err.response.status === 404) {
            usernameError.value = "Invalid username.";
        } else if (err.response && err.response.status === 401) {
            passwordError.value = "Invalid password.";
        } else {
            error.value = "An error occurred during login." + err;
        }
    }
    loading.value = false;
};
</script>
<template>
    <form @submit.prevent="Login" class="border px-5 py-4 rounded-4 bg-transparent shadow-lg mx-auto">
        <legend class="text-center p-4">Login</legend>
        <div class="mb-3 input-box position-relative">
            <input v-bind="loading.value ? { disabled: true } : {}" v-model="username" type="text" id="username"
                class="position-relative border-0 border-bottom border-2 border-danger w-100 p-2" required>
            <label for="username" class="form-label position-absolute text-danger pt-5">Username</label>
            <i class="bi bi-person-circle position-absolute text-danger fs-5 pt-2"></i>
            <p class="text-danger" v-if="usernameError">{{ usernameError }}</p>
        </div>
        <div class="mb-3 input-box position-relative">
            <input v-bind="loading.value ? { disabled: true } : {}" v-model="password" type="password" id="password"
                class="position-relative border-0 border-bottom border-2 border-danger w-100 p-2" required>
            <label for="password" class="form-label position-absolute text-danger pt-5">Password</label>
            <i class="bi bi-lock-fill position-absolute text-danger fs-5 pt-2"></i>
            <p class="text-danger" v-if="passwordError">{{ passwordError }}</p>
        </div>
        <div class="mb-3 d-flex justify-content-between align-items-center">
            <span class="d-flex align-items-center mb-0">
                <input type="checkbox" v-model="rememberMe" class="me-2 mt-1 border" />
                <span class="text-danger">Remember me</span>
            </span>

            <router-link to="/forgot-password" class="text-danger underline">
                Forgot Password?
            </router-link>
        </div>
        <p class="text-danger" v-if="error">{{ error }}</p>
        <button type="submit" v-bind:class="loading ? 'btn loadingBtn text-light' : 'btn text-light'" id="submitBtn">
            <span v-if="loading" class="spinner-border spinner-border-sm text-light" role="status"
                aria-hidden="true"></span>
            {{ loading ? ' Logging In...' : 'Submit' }}
        </button>
        <div class="mb-3 mt-3 text-center">
            Don't have an account? 
            <router-link to="/signup" class="text-danger underline">Register</router-link>
        </div>
    </form>
</template>
<style scoped>
form {
    width: 400px;
    height: 440px;
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.4)
}
legend {
    background: linear-gradient(90deg, #B22222, #FF6B6B);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}

#password,
#username {
    background: transparent;
    border: none;
    outline: none;
}
.input-box label {
    z-index: 1;
    transform: translateY(-50%);
    pointer-events: none;
    left: 5px;
    transition: .5s;
}
.input-box input:focus~label,
.input-box input:valid~label {
    transform: translateY(-85%);
}

i {
    right: 5px;
}
.underline {
    text-decoration: none;
}
.underline:hover {
    text-decoration: underline;
}
#submitBtn {
    width: 100%;
    height: 45px;
    background-color: #B22222;
    border: none;
    outline: none;
    border-radius: 6px;
    font-size: 1.1em;
    font-weight: 500;
}
.loadingBtn {
    background: #FF9999 !important;
}
</style>