<script setup>
import { ref } from 'vue';
import axios from 'axios';
import { user } from '../utils/constants.js';
import { useRouter } from 'vue-router';

const username = ref('');
const password = ref('');
const loading = ref(false);
const error = ref('');
const router = useRouter();

const signup = async () => {
    if (loading.value) return;
    loading.value = true;
    error.value = '';
    let res = null;
    try {
        const usernameValue = username.value;
        const passwordValue = password.value;
        res = await axios.post(`${user}/signup`, { username: usernameValue, password: passwordValue }, { headers: { 'Content-Type': 'application/json' } });
        if (res && res.data) {
            username.value = '';
            password.value = '';
            router.push('/login');
        } else {
            error.value = 'Sign up failed. Please try again.';
        }
    } catch (err) {
        console.error(err.response ? err.response.data : err.message);
        error.value = err.response && err.response.data ? err.response.data.error : 'An error occurred. Please try again.';
    }
    loading.value = false;
};
</script>
<template>
    <form @submit.prevent="signup" class="border px-5 py-4 rounded-4 bg-transparent shadow-lg mx-auto">
        <legend class="text-center p-4">SignUp</legend>
        <div class="mb-3 input-box position-relative">
            <input :disabled="loading" v-model="username" type="text" id="username"
                class="position-relative border-0 border-bottom border-2 border-danger w-100 p-2" required>
            <label for="username" class="form-label position-absolute text-danger pt-5">Username</label>
            <i class="bi bi-person-circle position-absolute text-danger fs-5 pt-2"></i>
        </div>
        <div class="mb-3 input-box position-relative">
            <input :disabled="loading" v-model="password" type="password" id="password"
                class="position-relative border-0 border-bottom border-2 border-danger w-100 p-2" required>
            <label for="password" class="form-label position-absolute text-danger pt-5">Password</label>
            <i class="bi bi-lock-fill position-absolute text-danger fs-5 pt-2"></i>
        </div>
        <div class="mb-3 d-flex justify-content-between align-items-center">
            <span class="d-flex align-items-center mb-0">
                <input type="checkbox" class="me-2 mt-1 border" />
                <span class="text-danger">I agree to the <router-link to="/forgot-password"
                        class="text-danger underline">
                        Terms & conditions
                    </router-link></span>
            </span>
        </div>
        <p class="text-danger" v-if="error">{{ error }}</p>
        <button type="submit" v-bind:class="loading ? 'btn loadingBtn text-light' : 'btn text-light'" id="submitBtn">
            <span v-if="loading" class="spinner-border spinner-border-sm text-white" role="status"
                aria-hidden="true"></span>
            {{ loading ? ' Signing In...' : 'Submit' }}
        </button>
        <div class="mb-3 mt-3 text-center">
            Already have an account?
            <router-link to="/login" class="text-danger underline">LogIn</router-link>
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
