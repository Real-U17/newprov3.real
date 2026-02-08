<template>
  <div class="min-h-screen flex items-center justify-center p-4 bg-gray-100 font-prompt">
    
    <div class="w-full max-w-5xl bg-white rounded-[2rem] overflow-hidden flex flex-col md:flex-row min-h-[600px] shadow-2xl fade-in">
      
      <div class="w-full md:w-5/12 relative bg-gradient-to-br from-indigo-900 via-blue-800 to-blue-600 text-white px-12 pt-10 pb-12 flex flex-col justify-start overflow-hidden">
        
        <div class="relative z-10 mb-10 text-center">
          <img 
            src="/logo.png" 
            alt="Logo" 
            class="w-32 h-32 mb-8 mx-auto object-contain drop-shadow-lg" 
          />
          
          <h1 class="text-5xl font-bold mb-6 leading-tight">ระบบประเมินบุคลากร</h1>
          <p class="text-blue-100 text-sm font-light leading-relaxed max-w-xs mx-auto opacity-90">
            ยินดีต้อนรับเข้าสู่ระบบประเมินบุคลากร<br>
            กรุณาลงชื่อเข้าใช้งานเพื่อเริ่มการประเมิน<br>
            และจัดการข้อมูลของคุณ
          </p>
        </div>

        <div class="waves-container">
          <svg class="waves" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
          viewBox="0 24 150 28" preserveAspectRatio="none" shape-rendering="auto">
            <defs>
              <path id="gentle-wave" d="M-160 44c30 0 58-18 88-18s 58 18 88 18 58-18 88-18 58 18 88 18 v44h-352z" />
            </defs>
            <g class="parallax">
              <use xlink:href="#gentle-wave" x="48" y="0" />
              <use xlink:href="#gentle-wave" x="48" y="3" />
              <use xlink:href="#gentle-wave" x="48" y="5" />
              <use xlink:href="#gentle-wave" x="48" y="7" />
            </g>
          </svg>
        </div>
      </div>

      <div class="w-full md:w-7/12 bg-white p-10 md:p-16 flex flex-col justify-center relative">
        <div class="max-w-md mx-auto w-full">
          <h2 class="text-3xl font-bold text-gray-800 mb-2">เข้าสู่ระบบ</h2>
          <p class="text-gray-400 mb-8 text-sm">กรอกข้อมูลเพื่อเข้าสู่ระบบประเมิน</p>

          <form @submit.prevent="handleLogin" class="space-y-5">
            
            <div>
              <label class="block text-gray-600 text-sm font-medium mb-2 pl-1">ชื่อผู้ใช้งาน</label>
              <div class="relative group">
                <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                  <i class="ph ph-user text-gray-400 text-xl group-focus-within:text-blue-500 transition-colors"></i>
                </div>
                <input 
                  v-model="username" 
                  type="text" 
                  required
                  class="w-full pl-12 pr-4 py-3.5 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-100 focus:border-blue-500 transition-all text-gray-700"
                  placeholder="ชื่อผู้ใช้งาน"
                >
              </div>
            </div>

            <div>
              <label class="block text-gray-600 text-sm font-medium mb-2 pl-1">รหัสผ่าน</label>
              <div class="relative group">
                <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                  <i class="ph ph-lock-key text-gray-400 text-xl group-focus-within:text-blue-500 transition-colors"></i>
                </div>
                <input 
                  v-model="password" 
                  :type="showPassword ? 'text' : 'password'" 
                  required
                  class="w-full pl-12 pr-12 py-3.5 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-100 focus:border-blue-500 transition-all text-gray-700"
                  placeholder="••••••••"
                >
                <button type="button" @click="showPassword = !showPassword" class="absolute inset-y-0 right-0 pr-4 flex items-center text-gray-400 hover:text-gray-600 focus:outline-none">
                  <i :class="['ph text-lg', showPassword ? 'ph-eye text-blue-500' : 'ph-eye-slash']"></i>
                </button>
              </div>
            </div>

            <div v-if="errorMsg" class="bg-red-50 text-red-500 text-sm p-3 rounded-lg flex items-center gap-2 animate-pulse">
               <i class="ph ph-warning-circle text-lg"></i> {{ errorMsg }}
            </div>

            <div class="flex items-center justify-between text-sm">
              <label class="flex items-center text-gray-500 cursor-pointer hover:text-gray-700">
                <input type="checkbox" class="w-4 h-4 rounded border-gray-300 text-blue-600 focus:ring-blue-500 mr-2">
                <span>จดจำฉันไว้</span>
              </label>
              <button type="button" @click="$router.push('/forgot-password')" class="text-blue-600 hover:text-blue-800 font-medium">
                ลืมรหัสผ่าน?
              </button>
            </div>

            <button 
              type="submit" 
              :disabled="loading"
              class="w-full py-3.5 px-4 bg-white border-2 border-blue-500 text-blue-600 rounded-xl font-bold shadow-sm hover:bg-blue-50 transition-all transform active:scale-[0.98] mt-4 flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed"
            >
              <span v-if="loading"><i class="ph ph-spinner animate-spin text-xl"></i> กำลังตรวจสอบ...</span>
              <span v-else>เข้าสู่ระบบ</span>
            </button>

            <div class="relative flex py-5 items-center">
              <div class="flex-grow border-t border-gray-200"></div>
              <span class="flex-shrink-0 mx-4 text-gray-400 text-xs">หรือ</span>
              <div class="flex-grow border-t border-gray-200"></div>
            </div>

            <div class="text-center space-y-4">
              <p class="text-gray-500 text-sm">ยังไม่มีบัญชีใช่หรือไม่?</p>
              <button type="button" @click="$router.push('/register')" class="w-full py-3.5 px-4 bg-gradient-to-r from-blue-600 to-indigo-600 text-white rounded-xl font-bold shadow-lg hover:shadow-blue-500/30 transition-all transform hover:-translate-y-0.5">
                ลงทะเบียนใหม่
              </button>
            </div>

          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useAuthStore } from '../stores/auth';

const router = useRouter();
const authStore = useAuthStore();

const username = ref('');
const password = ref('');
const showPassword = ref(false);
const errorMsg = ref('');
const loading = ref(false);

const handleLogin = async () => {
  loading.value = true;
  errorMsg.value = '';
  try {
    await authStore.login(username.value, password.value);
    router.push('/dashboard');
  } catch (err) {
    errorMsg.value = typeof err === 'string' ? err : 'ชื่อผู้ใช้งานหรือรหัสผ่านไม่ถูกต้อง';
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
/* Font Prompt */
.font-prompt {
  font-family: 'Prompt', sans-serif;
}

/* Wave Animation Styles */
.waves-container {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 50%;
  z-index: 1;
  pointer-events: none;
}

.waves {
  position: absolute;
  bottom: 0;
  width: 100%;
  height: 100%;
  min-height: 100px;
  max-height: 250px;
}

/* Parallax Animation */
.parallax > use {
  animation: move-forever 25s cubic-bezier(.55,.5,.45,.5) infinite;
}
.parallax > use:nth-child(1) {
  animation-delay: -2s;
  animation-duration: 7s;
  fill: rgba(255,255,255,0.7);
}
.parallax > use:nth-child(2) {
  animation-delay: -3s;
  animation-duration: 10s;
  fill: rgba(255,255,255,0.5);
}
.parallax > use:nth-child(3) {
  animation-delay: -4s;
  animation-duration: 13s;
  fill: rgba(255,255,255,0.3);
}
.parallax > use:nth-child(4) {
  animation-delay: -5s;
  animation-duration: 20s;
  fill: #fff;
}

@keyframes move-forever {
  0% { transform: translate3d(-90px,0,0); }
  100% { transform: translate3d(85px,0,0); }
}

/* Fade In Animation */
.fade-in {
  animation: fadeIn 0.5s ease-out;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>