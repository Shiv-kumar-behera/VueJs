<script setup>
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
    <section class="d-flex flex-column align-items-center justify-content-center text-center text-danger">
        <div class="content">
            <h1 class="display-3 fw-bold">Welcome to BlogPage</h1>
            <p class="lead fw-medium">Sharing thoughts, tutorials, and stories</p>
        </div>
        <div class="input-group w-50 mt-3">
            <input type="text" class="form-control rounded-start-pill border-end-0 text-light bg-secondary"
                placeholder="Search..." />
            <span class="input-group-text rounded-end-pill bg-secondary">
                <i class="bi bi-search text-light"></i>
            </span>
        </div>
    </section>
    <div class="text-center d-flex flex-row justify-content-center fw-bold mt-4">
        <h4 class="underline text-danger">Recent Posts</h4>
    </div>
    <div class="container mt-5 mb-5">
        <div class="row gx-4 gy-4">
            <div class="col-md-4" v-for="post in posts.slice(-3)" :key="post.id">
                <BlogCard :post="post"/>
            </div>
        </div>
    </div>
</template>

<style scoped>
.input-group .input-group-text {
    cursor: pointer;
}

.underline {
    display: inline-block;
    border-color: #B22222;
    border-bottom: 4px solid;
    padding-bottom: 2px;
}
</style>    