<template>
  <footer class="bg-dark text-white mt-5 pt-5 pb-4">
    <div class="container text-center text-md-start">
      <div class="row text-center text-md-start">

        <div class="col-md-3 mx-auto mt-3">
          <h5 class="text-uppercase mb-4 font-weight-bold blogpage-title">BlogPage</h5>
          <p class="text-muted">Sharing thoughts, tutorials, and stories. Join our community!</p>
          <p class="text-muted">© {{ currentYear }} All Rights Reserved.</p>
        </div>

        <div class="col-md-2 col-lg-2 col-xl-2 mx-auto mt-3">
          <h5 class="text-uppercase mb-4 font-weight-bold explore-title">Explore</h5>
          <p><router-link to="/" class="text-white text-decoration-none">Home</router-link></p>
          <p><router-link to="/#" class="text-white text-decoration-none">Topics</router-link></p>
          <p><router-link to="/#" class="text-white text-decoration-none">Authors</router-link></p>
          <p><router-link to="/posts" class="text-white text-decoration-none">All Posts</router-link></p>
        </div>

        <div class="col-md-3 col-lg-2 col-xl-2 mx-auto mt-3">
          <h5 class="text-uppercase mb-4 font-weight-bold support-title">Support</h5>
          <p><router-link to="/#" class="text-white text-decoration-none">About Us</router-link></p>
          <p><router-link to="/#" class="text-white text-decoration-none">Contact Us</router-link></p>
          <p><router-link to="/#" class="text-white text-decoration-none">Terms of Service</router-link></p>
          <p><router-link to="/#" class="text-white text-decoration-none">FAQ</router-link></p>
        </div>

        <div class="col-md-4 col-lg-3 col-xl-3 mx-auto mt-3">
          <h5 class="text-uppercase mb-4 font-weight-bold followus-title">Follow Us</h5>
          <p>
            <a href="https://facebook.com" target="_blank" class="text-white text-decoration-none">
              <i class="bi bi-facebook me-3"></i>Facebook
            </a>
          </p>
          <p>
            <a href="https://instagram.com" target="_blank" class="text-white text-decoration-none">
              <i class="bi bi-instagram me-3"></i>Instagram
            </a>
          </p>
          <p>
            <a href="https://twitter.com" target="_blank" class="text-white text-decoration-none">
              <i class="bi bi-twitter me-3"></i>Twitter
            </a>
          </p>
          <p>
            <a href="https://linkedin.com" target="_blank" class="text-white text-decoration-none">
              <i class="bi bi-linkedin me-3"></i>LinkedIn
            </a>
          </p>
        </div>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { ref } from 'vue';

const currentYear = ref(new Date().getFullYear());
</script>

<style scoped>
.bg-dark {
  background-color: #2c2c2c !important; 
}

.blogpage-title,
.explore-title,
.support-title,
.followus-title {
  background-image: linear-gradient(90deg, #B22222, #FF6B6B);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

p a {
  transition: color 0.3s ease;
}

p a:hover {
  color: #FF6B6B !important;
}

.text-muted {
    color: #b0b0b0 !important;
}
</style>
