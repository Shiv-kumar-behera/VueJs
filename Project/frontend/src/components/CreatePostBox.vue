<script setup>
import { ref } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';
import { useUserStore } from '@/stores/counter';
import { storeToRefs } from 'pinia';
import { jwtDecode } from 'jwt-decode';
import { post } from '@/utils/constants';

const title = ref('');
const content = ref('');
const router = useRouter();
const loading = ref(false);
const fileName = ref('');
const error = ref('');
const imageFile = ref(null);
const { token } = storeToRefs(useUserStore());
const author = ref('');

const handleFileChange = (event) => {
  const file = event.target.files[0];
  if (file) {
    fileName.value = file.name;
    imageFile.value = file;
  } else {
    fileName.value = '';
    imageFile.value = null;
  }
};

const createPost = async () => {
  if (loading.value) return;
  loading.value = true;
  error.value = '';

  try {
    const decodedToken = jwtDecode(token.value);
    author.value = decodedToken.username;

    const formData = new FormData();
    formData.append('title', title.value);
    formData.append('content', content.value);
    formData.append('author', author.value);

    if (imageFile.value) {
      formData.append('image', imageFile.value);
    }

    const res = await axios.post(`${post}/posts`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
        'Authorization': `Bearer ${token.value}`
      }
    });

    console.log('Post created successfully!');
    console.log(res.data);
  } catch (err) {
    error.value = 'An error occurred while creating the post.';
    console.error(err);
  } finally {
    loading.value = false;
    router.push("/posts")
  }
};
</script>

<template>
  <form @submit.prevent="createPost" class="border px-5 py-4 rounded-4 bg-transparent shadow-lg mx-auto">
    <legend class="text-center p-4">Create Post</legend>

    <div class="mb-3 input-box position-relative">
      <input v-model="title" type="text" id="title" class="form-control" required placeholder="Title">
      <i class="bi bi-card-heading text-danger"></i>
    </div>

    <div class="mb-3 input-box position-relative">
      <textarea v-model="content" id="content" class="form-control" required placeholder="Content"></textarea>
      <i class="bi bi-pencil-square text-danger"></i>
    </div>

    <div class="mb-3 input-box position-relative">
      <input type="file" id="image" class="d-none" @change="handleFileChange">
      <div class="input-group">
        <label for="image" class="btn btn-danger text-light w-100 upload-btn">
          <i class="bi bi-cloud-upload"></i> Choose Image
        </label>
      </div>
      <small class="text-secondary mt-1 d-block text-center">{{ fileName || 'No file chosen' }}</small>
    </div>

    <p class="text-danger" v-if="error">{{ error }}</p>
    <button type="submit" :class="loading ? 'btn loadingBtn text-light' : 'btn text-light'" id="createBtn">
      <span v-if="loading" class="spinner-border spinner-border-sm text-light" role="status" aria-hidden="true"></span>
      {{ loading ? ' Creating...' : 'Create' }}
    </button>
  </form>
</template>

<style scoped>
form {
  width: 400px;
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.4);
}

legend {
  background: linear-gradient(90deg, #B22222, #FF6B6B);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

.form-control {
  background: transparent;
  border: none;
  border-bottom: 2px solid #B22222;
  border-radius: 0;
  color: #B22222;
  padding-left: 35px;
}

.form-control:focus {
  box-shadow: none;
  border-color: #FF6B6B;
}

.form-control::placeholder {
  color: rgba(178, 34, 34, 0.7);
}

.input-box i {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  left: 10px;
  font-size: 1.1em;
}

.upload-btn {
  background-color: #B22222;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.upload-btn:hover {
  background-color: #FF6B6B;
}

.upload-btn i {
  margin-right: 8px;
  position: static;
  transform: none;
}

#createBtn {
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