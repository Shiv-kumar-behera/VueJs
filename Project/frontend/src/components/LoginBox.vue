<script setup>
import { user } from '@/utils/constants';
import { ref } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';
import { loginUser } from '@/utils/auth';

const username = ref('');
const password = ref('');
const router = useRouter();
const loading = ref(false);
const usernameError = ref("");
const passwordError = ref("");
const error = ref("");

const login = async () => {
    if (loading.value) return;
    loading.value = true;
    error.value = "";
    usernameError.value = "";
    passwordError.value = "";
    try {
        const res = await axios.post(`${user}/login`, { username: username.value, password: password.value });
        if (res && res.data) {
            loginUser(res.data.token)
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
            error.value = "An error occurred during login.";
        }
    }
    loading.value = false;
};
</script>
<template>
    <form @submit.prevent="login" class="border p-4 rounded shadow w-50 mx-auto mt-5 opacity-75 bg-light ">
        <legend class="text-center">Login</legend>
        <div class="mb-3">
            <label for="username" class="form-label">Username</label>
            <input v-bind="loading.value ? { disabled: true } : {}" v-model="username" type="text" id="username"
                class="form-control" placeholder="username" required>
            <p class="text-danger" v-if="usernameError">{{ usernameError }}</p>
        </div>
        <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input v-bind="loading.value ? { disabled: true } : {}" v-model="password" type="password" id="password"
                class="form-control" placeholder="password" required>
            <p class="text-danger" v-if="passwordError">{{ passwordError }}</p>
        </div>
        <p class="text-danger" v-if="error">{{ error }}</p>
        <button type="submit" v-bind:class="loading ? 'btn btn-secondary' : 'btn btn-primary'">
            <span v-if="loading" class="spinner-border spinner-border-sm text-primary" role="status"
                aria-hidden="true"></span>
            {{ loading ? ' Logging In...' : 'Submit' }}
        </button>
    </form>
</template>
<style scoped></style>