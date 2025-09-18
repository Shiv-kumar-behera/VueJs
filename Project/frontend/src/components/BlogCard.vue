<script setup>
import { ref } from 'vue';

const props = defineProps({
    post: {
        type: Object,
        required: true
    }
});
const img = ref({
    src: props.post.image,
    alt: props.post.title
});

const getResizedImageUrl = (url, width, height) => {
    if (!url) return '';
    return url.replace(
        "/upload/",
        `/upload/w_${ width },h_${ height },c_fill,f_auto,q_auto/`
    );
};
</script>
<template>
    <div class="card mb-3">
        <img :src="img.src" class="card-img-top" :alt="img.alt" />   
    </div>
</template>