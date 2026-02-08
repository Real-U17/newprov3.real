<template>
  <div class="min-h-screen flex items-center justify-center p-4 bg-gray-100 font-prompt">
    
    <div class="w-full max-w-6xl bg-white rounded-[2rem] overflow-hidden flex flex-col md:flex-row shadow-2xl fade-in min-h-[700px]">
      
      <div class="w-full md:w-5/12 relative bg-gradient-to-br from-indigo-900 via-blue-800 to-blue-600 text-white px-12 pt-10 pb-12 flex flex-col justify-start overflow-hidden">
        
        <div class="relative z-10 mb-10 text-center">
            <img 
                src="/logo.png" 
                alt="Logo" 
                class="w-32 h-32 mb-8 mx-auto object-contain drop-shadow-lg" 
            />

            <h1 class="text-4xl font-bold mb-4 leading-tight">ระบบประเมินบุคลากร</h1>
            <p class="text-blue-100 text-sm font-light leading-relaxed max-w-xs mx-auto opacity-90 mb-8">
                สมัครสมาชิกเพื่อเข้าใช้งานระบบประเมิน<br>
                กรุณากรอกข้อมูลให้ครบถ้วนเพื่อความถูกต้อง
            </p>

            <div class="bg-white/10 backdrop-blur-sm rounded-xl p-4 text-left max-w-xs mx-auto border border-white/20">
                <div class="flex items-center gap-3 mb-2">
                    <div class="w-8 h-8 rounded-full bg-green-400 flex items-center justify-center text-indigo-900"><i class="ph ph-check-fat text-lg"></i></div>
                    <span class="text-sm font-medium">ระบบประเมินออนไลน์</span>
                </div>
                <div class="flex items-center gap-3 mb-2">
                    <div class="w-8 h-8 rounded-full bg-blue-400 flex items-center justify-center text-indigo-900"><i class="ph ph-check-fat text-lg"></i></div>
                    <span class="text-sm font-medium">ติดตามผลได้ทันที</span>
                </div>
                <div class="flex items-center gap-3">
                    <div class="w-8 h-8 rounded-full bg-purple-400 flex items-center justify-center text-indigo-900"><i class="ph ph-check-fat text-lg"></i></div>
                    <span class="text-sm font-medium">ปลอดภัยและใช้งานง่าย</span>
                </div>
            </div>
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

      <div class="w-full md:w-7/12 bg-white p-8 md:p-12 overflow-y-auto">
        <div class="max-w-xl mx-auto">
            <div class="flex justify-between items-center mb-6">
                <h2 class="text-3xl font-bold text-gray-800">ลงทะเบียนใหม่</h2>

            </div>

            <form @submit.prevent="handleRegister" class="space-y-5">
                
                <div>
                    <label class="block text-gray-600 text-sm font-medium mb-1.5 pl-1">ชื่อ-นามสกุล <span class="text-red-500">*</span></label>
                    <div class="relative group">
                        <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                            <i class="ph ph-identification-card text-gray-400 text-xl group-focus-within:text-blue-500 transition-colors"></i>
                        </div>
                        <input v-model="form.name" type="text" required placeholder="นายรักเรียน เพียรศึกษา"
                            class="w-full pl-12 pr-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-100 focus:border-blue-500 transition-all text-gray-700"
                        >
                    </div>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
                    <div>
                        <label class="block text-gray-600 text-sm font-medium mb-1.5 pl-1">ชื่อผู้ใช้ (Login) <span class="text-red-500">*</span></label>
                        <div class="relative group">
                            <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                                <i class="ph ph-user text-gray-400 text-xl group-focus-within:text-blue-500 transition-colors"></i>
                            </div>
                            <input v-model="form.username" type="text" required placeholder="teacher01"
                                class="w-full pl-12 pr-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-100 focus:border-blue-500 transition-all text-gray-700"
                            >
                        </div>
                    </div>

                    <div>
                        <label class="block text-gray-600 text-sm font-medium mb-1.5 pl-1">แผนกวิชา <span class="text-red-500">*</span></label>
                        <div class="relative group">
                            <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                                <i class="ph ph-buildings text-gray-400 text-xl group-focus-within:text-blue-500 transition-colors"></i>
                            </div>
                            <select v-model="form.department" required
                                class="w-full pl-12 pr-10 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-100 focus:border-blue-500 transition-all text-gray-700 appearance-none cursor-pointer"
                            >
                                <option value="" disabled>เลือกแผนกวิชา</option>
                                <option v-for="dept in departments" :key="dept" :value="dept">{{ dept }}</option>
                            </select>
                            <div class="absolute inset-y-0 right-0 pr-4 flex items-center pointer-events-none">
                                <i class="ph ph-caret-down text-gray-400"></i>
                            </div>
                        </div>
                    </div>
                </div>

                <div>
                    <label class="block text-gray-600 text-sm font-medium mb-1.5 pl-1">รหัสผ่าน <span class="text-red-500">*</span></label>
                    <div class="relative group">
                        <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                            <i class="ph ph-lock-key text-gray-400 text-xl group-focus-within:text-blue-500 transition-colors"></i>
                        </div>
                        <input v-model="form.password" :type="showPass ? 'text' : 'password'" required placeholder="8 ตัวขึ้นไป (A-Z, 0-9)"
                            class="w-full pl-12 pr-12 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-100 focus:border-blue-500 transition-all text-gray-700"
                        >
                        <button type="button" @click="showPass = !showPass" class="absolute inset-y-0 right-0 pr-4 flex items-center text-gray-400 hover:text-gray-600">
                             <i :class="['ph text-lg', showPass ? 'ph-eye text-blue-500' : 'ph-eye-slash']"></i>
                        </button>
                    </div>
                    <p class="text-xs text-gray-400 mt-1 pl-1 flex items-center gap-1">
                        <i class="ph ph-info"></i> ต้องมีอย่างน้อย 8 ตัวอักษร (ภาษาอังกฤษและตัวเลขเท่านั้น)
                    </p>
                </div>

                <div>
                    <label class="block text-gray-600 text-sm font-medium mb-1.5 pl-1">ยืนยันรหัสผ่าน <span class="text-red-500">*</span></label>
                    <div class="relative group">
                        <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                            <i class="ph ph-check-circle text-gray-400 text-xl group-focus-within:text-blue-500 transition-colors"></i>
                        </div>
                        <input v-model="form.confirmPassword" type="password" required placeholder="••••••••"
                            class="w-full pl-12 pr-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-100 focus:border-blue-500 transition-all text-gray-700"
                        >
                    </div>
                </div>

                <div v-if="errorMsg" class="bg-red-50 text-red-500 text-sm p-3 rounded-xl flex items-center gap-2 animate-pulse border border-red-100">
                    <i class="ph ph-warning-circle text-lg"></i> {{ errorMsg }}
                </div>

                <button type="submit" :disabled="loading" 
                    class="w-full py-3.5 px-4 bg-gradient-to-r from-blue-600 to-indigo-600 text-white rounded-xl font-bold shadow-lg hover:shadow-blue-500/30 transition-all transform hover:-translate-y-0.5 mt-4 disabled:opacity-70 disabled:cursor-not-allowed flex items-center justify-center gap-2"
                >
                    <span v-if="loading"><i class="ph ph-spinner animate-spin text-xl"></i> กำลังบันทึก...</span>
                    <span v-else>สมัครสมาชิก</span>
                </button>

                 <div class="text-center mt-6">
                    <p class="text-gray-500 text-sm">มีบัญชีอยู่แล้ว? 
                        <a href="#" @click.prevent="$router.push('/login')" class="text-blue-600 font-bold hover:underline">เข้าสู่ระบบ</a>
                    </p>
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
import Swal from 'sweetalert2';

const router = useRouter();
const authStore = useAuthStore();
const showPass = ref(false);

const form = ref({
    name: '',
    username: '',
    password: '',
    confirmPassword: '',
    department: '',
    role: 'user'
});

const departments = [
    'ช่างยนต์', 'ตัวถังและสีรถยนต์', 'ช่างกลโรงงาน', 'ช่างกลโรงงาน',
    'ช่างเชื่อมโลหะ', 'ช่างซ่อมบำรุง', 'ช่างไฟฟ้า', 'อิเล็กทรอนิกส์',
    'เมคคาทรอนิกส์และหุ่นยนต์', 'ช่างก่อสร้าง', 'โยธา', 'สถาปัตยกรรม',
    'การบัญชี', 'การตลาด', 'เทคโนโลยีธุรกิจดิจิทัล', 'เทคโนโลยีสารสนเทศ'
];

const errorMsg = ref('');
const loading = ref(false);

const handleRegister = async () => {
  errorMsg.value = '';

  // Validation
  if (!form.value.department) {
      errorMsg.value = 'กรุณาเลือกแผนกวิชา';
      return;
  }
  const passwordRegex = /^[a-zA-Z0-9]{8,}$/;
  if (!passwordRegex.test(form.value.password)) {
      errorMsg.value = 'รหัสผ่านต้องมีอย่างน้อย 8 ตัวอักษร และเป็นภาษาอังกฤษหรือตัวเลขเท่านั้น';
      return;
  }
  if (form.value.password !== form.value.confirmPassword) {
      errorMsg.value = 'รหัสผ่านยืนยันไม่ตรงกัน';
      return;
  }

  loading.value = true;
  try {
    await authStore.register(form.value);
    Swal.fire({
        icon: 'success',
        title: 'ลงทะเบียนสำเร็จ!',
        text: 'บัญชีของคุณถูกสร้างเรียบร้อยแล้ว',
        confirmButtonColor: '#2563eb',
        timer: 2000
    });
    router.push('/login');
  } catch (err) {
    errorMsg.value = typeof err === 'string' ? err : 'เกิดข้อผิดพลาดในการลงทะเบียน';
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.font-prompt { font-family: 'Prompt', sans-serif; }
.waves-container {
  position: absolute; bottom: 0; left: 0; width: 100%; height: 50%; z-index: 1; pointer-events: none;
}
.waves {
  position: absolute; bottom: 0; width: 100%; height: 100%; min-height: 100px; max-height: 250px;
}
.parallax > use { animation: move-forever 25s cubic-bezier(.55,.5,.45,.5) infinite; }
.parallax > use:nth-child(1) { animation-delay: -2s; animation-duration: 7s; fill: rgba(255,255,255,0.7); }
.parallax > use:nth-child(2) { animation-delay: -3s; animation-duration: 10s; fill: rgba(255,255,255,0.5); }
.parallax > use:nth-child(3) { animation-delay: -4s; animation-duration: 13s; fill: rgba(255,255,255,0.3); }
.parallax > use:nth-child(4) { animation-delay: -5s; animation-duration: 20s; fill: #fff; }
@keyframes move-forever {
  0% { transform: translate3d(-90px,0,0); } 100% { transform: translate3d(85px,0,0); }
}
.fade-in { animation: fadeIn 0.5s ease-out; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
</style>