<script setup>
import { useUserStore } from '@/stores/counter'
import { useRouter } from 'vue-router';
const router = useRouter();
const { logout } = useUserStore()
logout();
router.push('/login')

</script>