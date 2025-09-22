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
    alt: props.post.title,
});
const id = ref(props.post.id)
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
        <router-link :to="{name: 'post-details', params: {id: id}}">
            <img :src="img.src" class="card-img-top" :alt="img.alt" />
        </router-link>  
    </div>
</template>

<style scoped>
.card {
    cursor: pointer;
}
</style>