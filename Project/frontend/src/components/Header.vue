<script setup>
import { useUserStore } from '@/stores/counter'
import { storeToRefs } from 'pinia';
const { isLoggedIn } = storeToRefs(useUserStore())
</script>
<template>
    <nav
        class="navbar navbar-expand-lg position-fixed-top py-3 px-5 mb-5 d-flex justify-content-space-between align-items-center">
        <div class="container-fluid">
            <a class="navbar-brand fs-2 user-select-none" href="#">BlogPage</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav"
                aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto position-relative fs-6 text-white text-decoration-none fw-medium">
                    <li v-if="!isLoggedIn" class="nav-item">
                        <router-link class="nav-link divider" aria-current="page" to="/">Home</router-link>
                    </li>
                    <li v-if="isLoggedIn" class="nav-item">
                        <router-link class="nav-link ms-4 divider" to="/create-post">Create Post</router-link>
                    </li>
                    <li class="nav-item">
                        <router-link class="nav-link ms-4 divider" to="/posts">All
                            Posts</router-link>
                    </li>
                    <li v-if="isLoggedIn" class="nav-item">
                        <router-link class="nav-link ms-4 divider" to="/update-profile">Update Profile</router-link>
                    </li>
                    <li v-if="!isLoggedIn" class="nav-item">
                        <router-link
                            class="nav-link btn btn-outline-light border border-2 border-danger bg-danger rounded-pill focus-none cursor-pointer fs-6 text-white fw-medium ms-4 login"
                            to="/login">LogIn</router-link>
                    </li>
                    <li v-if="!isLoggedIn" class="nav-item">
                        <router-link
                            class="nav-link btn btn-outline-light bg-light text-danger border border-danger border-2 rounded-pill focus-none cursor-pointer fs-6 fw-medium ms-4 signup"
                            to="/signup">SignUp</router-link>
                    </li>
                    <li v-if="isLoggedIn" class="nav-item">
                        <router-link
                            class="nav-link btn btn-outline-light bg-light text-danger border border-danger border-2 rounded-pill focus-none cursor-pointer fs-6 fw-medium ms-4 signup"
                            to="/logout">Log Out</router-link>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
</template>

<style scoped>
.navbar {
    z-index: 99;
    background: rgba(0, 0, 0, 0.5);
}
  
.navbar-brand {
    color: white;
}
.navbar-brand:hover {
    color: #B22222;
}
.nav-link {
    color: white;
}

.nav-link:hover {
    color: #B22222;
}

.divider {
    position: relative;
    font-weight: 600;
}

.divider::after {
    content: '';
    position: absolute;
    bottom: -5px;
    left: 0;
    width: 100%;
    height: 3px;
    background: #dc3545;
    border-radius: 5px;
    transform-origin: right;
    transform: scaleX(0);
    transition: transform 0.5s;
}

.divider:hover::after {
    transform-origin: left;
    transform: scaleX(1);
}

.btn {
    width: 130px;
    height: 50px;
    transition: 0.5s, color 0.2 ease;
}

.login:hover {
    background: linear-gradient(90deg, #B22222, #FF6B6B);
    border-color: #FF6B6B !important;
}

.signup {
    background-color: white;
    color: #B22222;
}

.signup:hover {
    background: linear-gradient(90deg, #B22222, #FF6B6B);
    color: #fff !important;
    border-color: #FF6B6B;
}
</style>