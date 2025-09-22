import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Login from '../views/Login.vue'
import SignUp from '../views/SignUp.vue'
import AllPosts from '../views/AllPosts.vue'
import CreatePost from '@/views/CreatePost.vue'
import LogOut from '@/views/LogOut.vue'
import UpdateProfile from '@/views/UpdateProfile.vue'
import PostDetails from '@/views/PostDetails.vue'
import ForgotPassword from '@/components/ForgotPassword.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: Home,
    },
    {
      path: '/login',
      name: 'login',
      component: Login,
    },
    {
      path: '/signup',
      name: 'signup',
      component: SignUp
    },
    {
      path: '/posts',
      name: 'posts',
      component: AllPosts
    },
    {
      path: '/create-post',
      name: 'create-post',
      component: CreatePost
    },
    {
      path: '/update-profile',
      name: 'update-profile',
      component: UpdateProfile
    },
    {
      path: '/logout',
      name: 'logout',
      component: LogOut
    },
    {
      path: '/post-details/:id',
      name: 'post-details',
      component: PostDetails
    },
    {
      path: '/forgot-password',
      name: 'forgot-password',
      component: ForgotPassword
    }
  ]
})



export default router
