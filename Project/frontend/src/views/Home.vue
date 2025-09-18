<script setup>
import Header from '../components/Header.vue';
import BlogCard from '../components/BlogCard.vue';
import { post } from '@/utils/constants';
import { ref, onMounted } from 'vue';
import axios from 'axios';

const posts = ref([]);
onMounted(async () => {
    try {
        const response = await axios.get(`${post}/posts`);
        if (response.status === 200) {
            posts.value = response.data;
        } else {
            console.error('Failed to fetch posts:', response.statusText);

        }
    } catch (error) {
        console.error('There was a problem with the fetch operation:', error);
    }
});
</script>

<template>
    <div class="hero-section">
        <Header />
        <section class="hero d-flex flex-column align-items-center justify-content-center text-center text-light"
            style="height: 60vh; background: url('/hero-bg.jpg') center/cover no-repeat;">
            <div class="overlay"></div>
            <div class="content">
                <h1 class="display-3 fw-bold">Welcome to BlogPage</h1>
                <p class="lead">Sharing thoughts, tutorials, and stories</p>
            </div>
            <div class="input-group w-50 mt-3">
                <input type="text" class="form-control rounded-start-pill border-end-0" placeholder="Search..." />
                <span class="input-group-text rounded-end-pill cursor-pointer">
                    <i class="bi bi-search"></i>
                </span>
            </div>
        </section>
        <div class="text-center d-flex flex-row justify-content-center fw-bold mt-4">
                <h4 class="gradient-underline text-white">Latest Posts</h4>
            </div>
        <div class="container mt-5 mb-5">
            <div class="row gx-4 gy-4">
                <div class="col-md-4" v-for="post in posts.slice(-3)" :key="post.id">
                    <BlogCard :post="post" />
                </div>
            </div>
        </div>
    </div>
</template>

<style scoped>
.gradient-underline {
    display: inline-block;
    border-bottom: 4px solid transparent;
    border-image: linear-gradient(90deg, #ce02f2, #63f303);
    border-image-slice: 1;
    padding-bottom: 2px;
}

.hero {
    position: relative;
}

.hero .overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.5);
}

.hero .content {
    position: relative;
    z-index: 2;
}
</style>