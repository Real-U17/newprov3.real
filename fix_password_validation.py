import os

# --- แก้ไขจุดนี้: ใช้ "." (โฟลเดอร์ปัจจุบัน) แทนชื่อโฟลเดอร์ ---
PROJECT_DIR = "." 
FRONTEND_SRC = os.path.join(PROJECT_DIR, "frontend", "src")

def create_file(path, content):
    # เช็คและสร้างโฟลเดอร์หากไม่มี
    if not os.path.exists(os.path.dirname(path)):
        # print(f"⚠️ Creating directory: {os.path.dirname(path)}")
        try:
            os.makedirs(os.path.dirname(path))
        except OSError as e:
            print(f"❌ Error creating directory: {e}")
            return

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"✅ Updated UI: {path}")

# รายชื่อแผนก (คงเดิมไว้)
departments_script = """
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
"""

# ==========================================
# 1. FRONTEND: Register.vue (เพิ่ม Validation)
# ==========================================
register_vue = """
<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-indigo-900 to-purple-800 font-sarabun p-4">
    <div class="bg-white p-8 rounded-2xl shadow-2xl w-full max-w-md fade-in">
      <div class="text-center mb-6">
        <h2 class="text-3xl font-bold text-gray-800">ลงทะเบียนใหม่</h2>
        <p class="text-gray-500 mt-2">สร้างบัญชีผู้ใช้งาน V-Evaluation</p>
      </div>
      
      <form @submit.prevent="handleRegister" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">ชื่อ-นามสกุล</label>
          <input v-model="form.name" type="text" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none" required placeholder="นายรักเรียน เพียรศึกษา" />
        </div>

        <div class="grid grid-cols-2 gap-4">
            <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">ชื่อผู้ใช้ (Login)</label>
                <input v-model="form.username" type="text" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none" required placeholder="teacher01" />
            </div>
            <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">แผนกวิชา</label>
                <select v-model="form.department" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none bg-white" required>
                    <option value="" disabled>เลือกแผนกวิชา</option>
                    <option v-for="dept in departments" :key="dept" :value="dept">{{ dept }}</option>
                </select>
            </div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">รหัสผ่าน</label>
          <input v-model="form.password" type="password" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none" required placeholder="8 ตัวขึ้นไป (A-Z, 0-9)" />
          <p class="text-xs text-gray-500 mt-1">* ต้องมีอย่างน้อย 8 ตัวอักษร (ภาษาอังกฤษและตัวเลขเท่านั้น)</p>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">ยืนยันรหัสผ่าน</label>
          <input v-model="form.confirmPassword" type="password" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none" required placeholder="••••••" />
        </div>

        <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">บทบาท</label>
            <select v-model="form.role" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none bg-white">
                <option value="user">ครูผู้สอน (User)</option>
                <option value="evaluator">กรรมการ (Evaluator)</option>
                <option value="admin">ผู้ดูแลระบบ (Admin)</option>
            </select>
        </div>
        
        <div v-if="errorMsg" class="text-red-500 text-sm text-center bg-red-50 p-3 rounded-lg border border-red-200">
            <div class="flex items-center justify-center gap-2">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                    <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clip-rule="evenodd" />
                </svg>
                {{ errorMsg }}
            </div>
        </div>

        <button type="submit" :disabled="loading" class="w-full bg-green-600 text-white py-3 rounded-lg font-bold hover:bg-green-700 transition shadow-lg transform hover:-translate-y-0.5">
          {{ loading ? 'กำลังบันทึก...' : 'สมัครสมาชิก' }}
        </button>
      </form>
      
      <div class="mt-6 text-center">
        <button @click="$router.push('/login')" class="text-indigo-600 hover:text-indigo-800 text-sm font-medium">
          ← กลับหน้าเข้าสู่ระบบ
        </button>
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

const form = ref({
    name: '',
    username: '',
    password: '',
    confirmPassword: '',
    department: '',
    role: 'user'
});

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

const handleRegister = async () => {
  errorMsg.value = '';

  // 1. ตรวจสอบแผนก
  if (!form.value.department) {
      errorMsg.value = 'กรุณาเลือกแผนกวิชา';
      return;
  }

  // 2. ตรวจสอบความยาวและรูปแบบรหัสผ่าน (Eng + Num only, >= 8 chars)
  const passwordRegex = /^[a-zA-Z0-9]{8,}$/;
  if (!passwordRegex.test(form.value.password)) {
      errorMsg.value = 'รหัสผ่านต้องมีอย่างน้อย 8 ตัวอักษร และเป็นภาษาอังกฤษหรือตัวเลขเท่านั้น';
      return;
  }

  // 3. ตรวจสอบการยืนยันรหัสผ่าน
  if (form.value.password !== form.value.confirmPassword) {
      errorMsg.value = 'รหัสผ่านยืนยันไม่ตรงกัน';
      return;
  }

  loading.value = true;

  try {
    await authStore.register(form.value);
    
    Swal.fire({
        icon: 'success',
        title: 'ลงทะเบียนสำเร็จ',
        text: 'กรุณาเข้าสู่ระบบด้วยบัญชีใหม่ของคุณ',
        timer: 2000,
        showConfirmButton: false
    });
    router.push('/login');

  } catch (err) {
    errorMsg.value = err;
  } finally {
    loading.value = false;
  }
};
</script>
"""

# ==========================================
# 2. FRONTEND: ForgotPassword.vue (เพิ่ม Validation)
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
          <input v-model="form.username" type="text" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none" required placeholder="เช่น teacher01" />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">แผนกวิชา (เพื่อยืนยันตัวตน)</label>
          <select v-model="form.department" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none bg-white" required>
              <option value="" disabled>เลือกแผนกวิชา</option>
              <option v-for="dept in departments" :key="dept" :value="dept">{{ dept }}</option>
          </select>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">รหัสผ่านใหม่</label>
          <input v-model="form.newPassword" type="password" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none" required placeholder="8 ตัวขึ้นไป (A-Z, 0-9)" />
          <p class="text-xs text-gray-500 mt-1">* ต้องมีอย่างน้อย 8 ตัวอักษร (ภาษาอังกฤษและตัวเลขเท่านั้น)</p>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">ยืนยันรหัสผ่านใหม่</label>
          <input v-model="form.confirmPassword" type="password" class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-indigo-500 outline-none" required placeholder="••••••" />
        </div>
        
        <div v-if="errorMsg" class="text-red-500 text-sm text-center bg-red-50 p-3 rounded-lg border border-red-200">
            <div class="flex items-center justify-center gap-2">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                    <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clip-rule="evenodd" />
                </svg>
                {{ errorMsg }}
            </div>
        </div>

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
    department: '',
    newPassword: '',
    confirmPassword: ''
});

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
  errorMsg.value = '';

  // 1. ตรวจสอบแผนก
  if (!form.value.department) {
      errorMsg.value = 'กรุณาเลือกแผนกวิชา';
      return;
  }

  // 2. ตรวจสอบความยาวและรูปแบบรหัสผ่าน (Eng + Num only, >= 8 chars)
  const passwordRegex = /^[a-zA-Z0-9]{8,}$/;
  if (!passwordRegex.test(form.value.newPassword)) {
      errorMsg.value = 'รหัสผ่านใหม่ต้องมีอย่างน้อย 8 ตัวอักษร และเป็นภาษาอังกฤษหรือตัวเลขเท่านั้น';
      return;
  }

  // 3. ตรวจสอบการยืนยันรหัสผ่าน
  if (form.value.newPassword !== form.value.confirmPassword) {
      errorMsg.value = 'รหัสผ่านใหม่ไม่ตรงกัน';
      return;
  }

  loading.value = true;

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
create_file(os.path.join(FRONTEND_SRC, "views", "Register.vue"), register_vue)
create_file(os.path.join(FRONTEND_SRC, "views", "ForgotPassword.vue"), forgot_password_vue)

print("✅ Updated Password Validation (Register & Forgot Password)!")