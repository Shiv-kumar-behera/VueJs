<template>
  <div class="container my-5">
    <div class="mb-4">
      <button @click="goBack" class="btn back-btn text-white">
        <i class="bi bi-arrow-left me-2"></i>Back to Posts
      </button>
    </div>

    <div v-if="postImage && author && content && created_at && title" class="post-card p-4 rounded shadow">
      
      <img :src="postImage" class="img-fluid rounded mb-4 w-100" :alt="title" />

      <h1 class="post-title">{{ title }}</h1>
      
      <div class="post-meta text-muted mb-4">
        <span>By {{ author }}</span> | <span>{{ formattedDate }}</span>
      </div>

      <div class="post-content" v-html="content"></div>
    </div>
    
    <div v-else class="text-center">
      <div v-if="loading" class="spinner-border text-danger" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
      <div v-if="error" class="alert alert-danger mt-3">{{ error }}</div>
    </div>
  </div>
</template>

<script setup>
import { post } from '@/utils/constants';
import axios from 'axios';
import { onMounted, ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router';

const router = useRouter()
const loading = ref(true)
const error = ref(null)
const id = ref(useRoute().params.id)
let postImage = ref("")
let author = ref("")
let content = ref("")
let created_at = ref("")
let title = ref("")

const formattedDate = computed(() => {
  if (created_at.value) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(created_at.value).toLocaleDateString('en-US', options);
  }
  return '';
});

onMounted(async () => {
  try {
    loading.value = true
    error.value = null
    const response = await axios.get(`${post}/posts/${id.value}`)
    if (response.status === 200) {
      postImage.value = response.data.image
      author.value = response.data.author
      content.value = response.data.content
      created_at.value = response.data.created_at
      title.value = response.data.title

    } else {
      console.error('Failed to fetch post:', response.statusText);
      error.value = 'Failed to load post. Please try again.';
    }
  } catch (error) {
    console.error('There was a problem with the fetch operation:', error);
    error.value = 'There was a problem with the fetch operation. Please try again.'
  } finally {
    loading.value = false;
  }
});
const goBack = () => {
  router.back();
};

</script>
<style scoped>
.back-btn {
  background-color: #B22222;
  border-color: #B22222;
  transition: background-color 0.3s;
}

.back-btn:hover {
  background-color: #FF6B6B;
}

.post-card {
  background-color: rgba(255, 255, 255, 0.9);
  border: 1px solid rgba(255, 255, 255, 0.4);
}

.post-title {
  font-size: 3.2rem;
  font-weight: bold;
  background: linear-gradient(90deg, #B22222, #FF6B6B);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

.post-meta {
  font-size: 1rem;
  color: #777;
}

.post-content p {
  line-height: 1.8;
  font-size: 1.1rem;
  color: #333;
}
</style>