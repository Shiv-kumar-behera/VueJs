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
    <form @submit.prevent="signup" class="border p-4 rounded shadow w-50 mx-auto mt-5 opacity-75 bg-light ">
        <legend class="text-center">Sign Up</legend>
        <div class="mb-3">
            <label for="username" class="form-label">Username</label>
            <input :disabled="loading.value" v-model="username" type="text" id="username" class="form-control" placeholder="username" required>
        </div>
        <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input :disabled="loading" v-model="password" type="password" id="password" class="form-control" placeholder="password" required>
        </div>
        <p v-if="error" class="text-danger">{{ error }}</p>
        <button type="submit" v-bind:class="loading ? 'btn btn-secondary' : 'btn btn-primary'">
            <span v-if="loading" class="spinner-border spinner-border-sm text-primary" role="status" aria-hidden="true"></span>
            {{ loading ? ' Signing Up...' : 'Submit' }}
        </button>
    </form>
</template>
