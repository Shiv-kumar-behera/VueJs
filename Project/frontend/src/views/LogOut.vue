<script setup>
import { logoutUser } from '@/utils/auth';
import { useRouter } from 'vue-router';
const router = useRouter();

logoutUser();
router.push('/login')

</script>