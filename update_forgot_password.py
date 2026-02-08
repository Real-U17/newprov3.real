import os

PROJECT_DIR = "v-eval-system"
FRONTEND_SRC = os.path.join(PROJECT_DIR, "frontend", "src")

def create_file(path, content):
    if not os.path.exists(os.path.dirname(path)):
        print(f"❌ Error: Path not found {os.path.dirname(path)}")
        return
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"✅ Updated UI: {path}")

# ==========================================
# FRONTEND: ForgotPassword.vue (Updated with Department Dropdown)
# ==========================================
forgot_password_vue = """
<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-indigo-900 to-purple-800 font-sarabun p-4">
    <div class="bg-white p-8 rounded-2xl shadow-2xl w-full max-w-md fade-in">
      <div class="text-center mb-6">
        <h2 class="text-2xl font-bold text-gray-800">ลืมรหัสผ่าน</h2>
        <p class="text-gray-500 mt-2">กรอกข้อมูลเพื่อตั้งรหัสผ่านใหม่</p>
      </div>
      
      <form @submit.prevent="handleReset" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">ชื่อผู้ใช้งาน (Username)</label>
          <input v-model="form.username" type="text" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none transition" required placeholder="เช่น teacher01" />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">แผนกวิชา (เพื่อยืนยันตัวตน)</label>
          <select v-model="form.department" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none bg-white transition" required>
              <option value="" disabled>เลือกแผนกวิชา</option>
              <option v-for="dept in departments" :key="dept" :value="dept">{{ dept }}</option>
          </select>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">รหัสผ่านใหม่</label>
          <input v-model="form.newPassword" type="password" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none transition" required placeholder="••••••" />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">ยืนยันรหัสผ่านใหม่</label>
          <input v-model="form.confirmPassword" type="password" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none transition" required placeholder="••••••" />
        </div>
        
        <div v-if="errorMsg" class="text-red-500 text-sm text-center bg-red-50 p-2 rounded">{{ errorMsg }}</div>

        <button type="submit" :disabled="loading" class="w-full bg-orange-500 text-white py-3 rounded-lg font-bold hover:bg-orange-600 transition shadow-lg transform hover:-translate-y-0.5">
          {{ loading ? 'กำลังดำเนินการ...' : 'รีเซ็ตรหัสผ่าน' }}
        </button>
      </form>
      
      <div class="mt-6 text-center">
        <button @click="$router.push('/login')" class="text-indigo-600 hover:text-indigo-800 text-sm font-medium transition">
          ← กลับหน้าเข้าสู่ระบบ
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import Swal from 'sweetalert2';

const router = useRouter();
const form = ref({
    username: '',
    department: '', // Default value empty string for select
    newPassword: '',
    confirmPassword: ''
});

// Standard Department List
const departments = [
    'เทคโนโลยีสารสนเทศ',
    'คอมพิวเตอร์ธุรกิจ',
    'การบัญชี',
    'การตลาด',
    'การเลขานุการ',
    'การโรงแรม',
    'ช่างยนต์',
    'ช่างไฟฟ้ากำลัง',
    'อิเล็กทรอนิกส์',
    'ก่อสร้าง',
    'สถาปัตยกรรม',
    'สามัญสัมพันธ์',
    'บริหารงานทั่วไป'
];

const errorMsg = ref('');
const loading = ref(false);

const handleReset = async () => {
  if (form.value.newPassword !== form.value.confirmPassword) {
      errorMsg.value = 'รหัสผ่านใหม่ไม่ตรงกัน';
      return;
  }
  if (!form.value.department) {
      errorMsg.value = 'กรุณาเลือกแผนกวิชา';
      return;
  }

  loading.value = true;
  errorMsg.value = '';

  try {
    const response = await axios.post('http://localhost:3000/api/users/reset-password', {
        username: form.value.username,
        department: form.value.department,
        newPassword: form.value.newPassword
    });
    
    Swal.fire({
        icon: 'success',
        title: 'สำเร็จ',
        text: 'รหัสผ่านของคุณถูกเปลี่ยนเรียบร้อยแล้ว',
        timer: 2000,
        showConfirmButton: false
    });
    router.push('/login');

  } catch (err) {
    errorMsg.value = err.response?.data?.message || 'ไม่พบข้อมูลผู้ใช้ หรือระบุแผนกไม่ถูกต้อง';
  } finally {
    loading.value = false;
  }
};
</script>
"""

# ==========================================
# EXECUTION
# ==========================================
create_file(os.path.join(FRONTEND_SRC, "views", "ForgotPassword.vue"), forgot_password_vue)
print("✅ Updated Forgot Password Page with Department Dropdown.")