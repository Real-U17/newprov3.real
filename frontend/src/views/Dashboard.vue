<template>
  <div class="min-h-screen flex flex-col bg-gray-50 font-sarabun">
    <nav class="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-30">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          <div class="flex items-center space-x-3">
            <img src="/logo.png" alt="Logo" class="h-10 w-auto object-contain" onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';" />
            <div class="hidden bg-indigo-600 p-1.5 rounded-lg text-white font-bold shadow-md items-center justify-center w-10 h-10">V</div>
            <span class="font-bold text-xl text-indigo-900 tracking-tight">ระบบประเมินบุคลากร</span>
          </div>
          <div class="flex items-center space-x-4">
            <div class="text-right hidden md:block">
              <div class="text-sm font-bold text-gray-900">{{ authStore.user?.name }}</div>
              <div class="text-xs text-gray-500 bg-gray-100 px-2 py-0.5 rounded-full inline-block mt-0.5">
                {{ roleMap[authStore.user?.role] || authStore.user?.role }}
              </div>
            </div>
            <button @click="logout" class="text-red-500 hover:bg-red-50 p-2 rounded-lg transition" title="ออกจากระบบ">
              <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </nav>
    <main class="flex-grow py-8">
      <div v-if="loading" class="text-center py-10 text-gray-500">กำลังโหลดข้อมูล...</div>
      <div v-else>
        <!-- Pass fetchTopics to Admin so it can refresh after editing -->
        <AdminDashboard v-if="authStore.user?.role === 'admin'" :users="users" :topics="topics" @update:users="fetchUsers" @update:topics="fetchTopics" />
        <UserDashboard v-if="authStore.user?.role === 'user'" :userData="currentUserData" :users="users" :topics="topics" @update:users="fetchUsers" />
        <EvaluatorDashboard v-if="authStore.user?.role === 'evaluator'" :users="users" :topics="topics" @update:users="fetchUsers" />
      </div>
    </main>
  </div>
</template>
<script setup>
import { ref, onMounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import { useAuthStore } from '../stores/auth';
import AdminDashboard from '../components/AdminDashboard.vue';
import UserDashboard from '../components/UserDashboard.vue';
import EvaluatorDashboard from '../components/EvaluatorDashboard.vue';

const authStore = useAuthStore();
const router = useRouter();
const users = ref([]);
const topics = ref([]); // Dynamic topics
const loading = ref(true);
const roleMap = { 'admin': 'ผู้ดูแลระบบ', 'user': 'ครูผู้รับการประเมิน', 'evaluator': 'กรรมการประเมิน' };

const currentUserData = computed(() => { return users.value.find(u => u.id === authStore.user?.id) || authStore.user; });

const fetchUsers = async () => { try { const response = await axios.get('http://localhost:3000/api/users'); users.value = response.data; if(authStore.user) { const me = users.value.find(u => u.id === authStore.user.id); if(me) authStore.user.status = me.status; } } catch (error) { console.error(error); } };

const fetchTopics = async () => { try { const response = await axios.get('http://localhost:3000/api/users/topics'); topics.value = response.data; } catch (e) { console.error(e); } };

const logout = () => { authStore.logout(); router.push('/login'); };

onMounted(async () => { 
    if (!authStore.isAuthenticated) { router.push('/login'); } 
    else { 
        loading.value = true;
        await Promise.all([fetchUsers(), fetchTopics()]); 
        loading.value = false;
    } 
});
</script>