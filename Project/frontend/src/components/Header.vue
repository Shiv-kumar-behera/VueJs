<script setup>
import { loggedIn } from '@/utils/auth';
</script>
<template>
    <nav class="navbar navbar-expand-lg">
        <div class="container-fluid">
            <a class="navbar-brand" href="#">BlogPage</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav"
                aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li v-if="!loggedIn" class="nav-item">
                        <router-link class="nav-link active" aria-current="page" to="/">Home</router-link>
                    </li>
                    <li v-if="loggedIn" class="nav-item">
                        <router-link class="nav-link" to="/create-post">Create Post</router-link>
                    </li>
                    <li class="nav-item">
                        <router-link class="nav-link" to="/posts">All Posts</router-link>
                    </li>
                    <li v-if="!loggedIn" class="nav-item">
                        <router-link class="nav-link" to="/login">LogIn</router-link>
                    </li>
                    <li v-if="!loggedIn" class="nav-item">
                        <router-link class="nav-link" to="/signup">SignUp</router-link>
                    </li>
                    <li v-if="loggedIn" class="nav-item">
                        <router-link class="nav-link" to="/update-profile">Update Profile</router-link>
                    </li>
                    <li v-if="loggedIn" class="nav-item">
                        <router-link class="nav-link" to="/logout">Log Out</router-link>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
</template>

<style scoped>
.nav-link {
    color: black !important;
}
</style>