import os

PROJECT_DIR = "."
FRONTEND_SRC = os.path.join(PROJECT_DIR, "frontend", "src")

def create_file(path, content):
    if not os.path.exists(os.path.dirname(path)):
        try:
            os.makedirs(os.path.dirname(path))
        except OSError:
            pass
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"✅ Updated UI: {path}")

# ==========================================
# FRONTEND: UserDashboard.vue (Real File Input)
# ==========================================
user_dashboard_vue = """
<template>
  <div class="max-w-5xl mx-auto px-4 fade-in py-8">
    
    <!-- Hidden File Input (สำหรับเรียกใช้เมื่อกดปุ่มอัปโหลด) -->
    <input type="file" ref="fileInput" class="hidden" @change="handleFileSelected" accept=".pdf,.jpg,.png,.jpeg" />

    <!-- Time Status Bar -->
    <div :class="`mb-8 border-l-4 p-4 rounded-xl shadow-sm flex items-center gap-3 ${timeStatus.color}`">
        <div :class="`p-2 rounded-full ${timeStatus.iconBg}`">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" v-if="timeStatus.isOpen"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" v-else><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"></path></svg>
        </div>
        <div>
            <h3 class="font-bold text-lg">{{ timeStatus.title }}</h3>
            <p class="text-sm opacity-90">{{ timeStatus.desc }}</p>
        </div>
    </div>

    <!-- Success State with PDF Download -->
    <div v-if="userData.status === 'submitted' || userData.status === 'completed'" class="bg-white rounded-3xl shadow-xl p-12 text-center border-t-8 border-green-500 mt-4 relative overflow-hidden">
      <div class="absolute top-0 left-0 w-full h-full bg-green-50 opacity-20 pointer-events-none"></div>
      
      <div class="mx-auto flex items-center justify-center h-28 w-28 rounded-full bg-green-100 mb-8 shadow-inner animate-bounce-slow">
        <svg class="w-14 h-14 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
      </div>
      
      <h2 class="text-3xl font-extrabold text-gray-800 mb-4">
        {{ userData.status === 'completed' ? 'การประเมินเสร็จสมบูรณ์' : 'ส่งแบบประเมินเรียบร้อยแล้ว' }}
      </h2>
      
      <p class="text-lg text-gray-600 mb-8 max-w-lg mx-auto">
        {{ userData.status === 'completed' 
            ? 'คุณได้รับการประเมินจากคณะกรรมการเรียบร้อยแล้ว สามารถตรวจสอบผลการประเมินและดาวน์โหลดเอกสารได้' 
            : 'ข้อมูลของคุณถูกบันทึกเข้าสู่ระบบอย่างปลอดภัย และกำลังรอการตรวจสอบจากคณะกรรมการ' 
        }}
      </p>

      <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
          <div class="inline-flex items-center bg-green-50 px-6 py-3 rounded-full text-green-700 font-bold border border-green-200">
             <span class="w-2 h-2 bg-green-500 rounded-full mr-3"></span>
             สถานะปัจจุบัน: {{ userData.status === 'completed' ? 'ประเมินเสร็จสิ้น' : 'รอการตรวจสอบ' }}
          </div>

          <button v-if="userData.status === 'completed'" @click="downloadResultPDF" class="bg-indigo-600 hover:bg-indigo-700 text-white px-6 py-3 rounded-full font-bold shadow-lg transition flex items-center transform hover:-translate-y-0.5">
              <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path></svg>
              ดาวน์โหลดผลการประเมิน (PDF)
          </button>
      </div>
    </div>

    <!-- Main Form -->
    <div v-else class="bg-white rounded-3xl shadow-xl shadow-indigo-100/50 overflow-hidden border border-gray-100">
      <div class="bg-gradient-to-r from-indigo-600 to-purple-600 px-8 py-8 text-white flex justify-between items-center relative overflow-hidden">
         <div class="absolute right-0 top-0 w-64 h-64 bg-white opacity-10 rounded-full -mr-12 -mt-12 blur-2xl"></div>
        <div class="relative z-10">
          <h2 class="text-3xl font-bold">แบบประเมินตนเอง</h2>
          <span class="bg-white/20 px-3 py-1 rounded-lg text-sm font-medium backdrop-blur-md mt-2 inline-block">ปีการศึกษา 2568</span>
        </div>
      </div>

      <div class="p-8 md:p-10 space-y-10">
        
        <!-- User Info Card -->
        <div class="bg-gradient-to-br from-indigo-50 to-white p-6 rounded-2xl border border-indigo-100 flex items-center gap-5">
            <div class="h-16 w-16 rounded-full bg-white border-2 border-indigo-100 flex items-center justify-center text-2xl font-bold text-indigo-600 shadow-sm">
                {{ userData.name.charAt(0) }}
            </div>
            <div>
                <h3 class="font-bold text-indigo-900 text-xl">{{ userData.name }}</h3>
                <p class="text-indigo-600 font-medium">{{ userData.department }}</p>
            </div>
             <div class="flex gap-3 ml-auto">
                    <button @click="startEdit" class="text-gray-500 hover:text-indigo-600 transition flex items-center gap-1 text-sm font-medium px-3 py-2 rounded-lg hover:bg-white border border-transparent hover:border-gray-200">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path></svg>
                        แก้ไขข้อมูล
                    </button>
                    <button @click="deleteAccount" class="text-red-400 hover:text-red-600 transition flex items-center gap-1 text-sm font-medium px-3 py-2 rounded-lg hover:bg-red-50 border border-transparent hover:border-red-100">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                        ลบบัญชี
                    </button>
            </div>
        </div>

        <!-- Edit Form Modal -->
        <div v-if="isEditing" class="fixed inset-0 bg-black/50 z-50 flex items-center justify-center p-4">
            <div class="bg-white p-6 rounded-2xl w-full max-w-md shadow-2xl">
                <h3 class="font-bold text-lg mb-4 text-gray-800">แก้ไขข้อมูลส่วนตัว</h3>
                <div class="space-y-4">
                    <div>
                        <label class="block text-sm text-gray-600 mb-1">ชื่อ-นามสกุล</label>
                        <input v-model="editForm.name" class="w-full border p-2 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none">
                    </div>
                    <div>
                        <label class="block text-sm text-gray-600 mb-1">แผนกวิชา</label>
                        <select v-model="editForm.department" class="w-full border p-2 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none bg-white">
                            <option value="" disabled>เลือกแผนกวิชา</option>
                            <option v-for="dept in departments" :key="dept" :value="dept">{{ dept }}</option>
                        </select>
                    </div>
                </div>
                <div class="flex justify-end gap-2 mt-6">
                    <button @click="isEditing=false" class="text-gray-500 hover:bg-gray-100 px-4 py-2 rounded-lg transition">ยกเลิก</button>
                    <button @click="saveProfile" class="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition font-medium">บันทึก</button>
                </div>
            </div>
        </div>

        <div v-for="(topic, idx) in topics" :key="topic.id" class="space-y-6">
          <div class="flex items-center gap-4 border-b border-gray-100 pb-2">
              <span class="flex items-center justify-center w-8 h-8 rounded-full bg-indigo-600 text-white font-bold text-sm">{{ idx + 1 }}</span>
              <h3 class="text-xl font-bold text-gray-800">{{ topic.name }}</h3>
          </div>
          
          <div class="grid gap-6">
            <div v-for="ind in topic.indicators" :key="ind.id" class="bg-white p-6 rounded-2xl border border-gray-200 hover:border-indigo-300 hover:shadow-md transition-all duration-300 group">
              <div class="flex justify-between items-start mb-4">
                <div>
                    <span class="font-bold text-gray-800 text-lg block mb-1">{{ ind.name }}</span>
                    <span class="text-sm text-gray-500 font-medium">{{ ind.desc }}</span>
                </div>
                <span class="shrink-0 text-xs font-bold bg-gray-100 px-3 py-1.5 rounded-lg text-gray-600 border border-gray-200 group-hover:bg-indigo-50 group-hover:text-indigo-600 transition-colors">Weight {{ ind.weight }}%</span>
              </div>
              
              <div class="bg-gray-50/50 p-4 rounded-xl border border-gray-100 flex flex-col md:flex-row items-center gap-6 justify-between">
                <!-- Score Selector -->
                <div class="flex flex-col items-center md:items-start gap-2">
                    <span class="text-xs font-bold text-gray-400 uppercase tracking-wider">คะแนนประเมินตนเอง</span>
                    <div class="flex gap-2">
                      <button v-for="s in 5" :key="s" @click="scores[ind.id]=s" 
                        :class="`w-10 h-10 rounded-full font-bold text-lg transition-all transform hover:scale-110 ${scores[ind.id]===s?'bg-indigo-600 text-white shadow-lg ring-4 ring-indigo-100':'bg-white text-gray-400 border border-gray-200 hover:border-indigo-300 hover:text-indigo-500'}`">
                        {{s}}
                      </button>
                    </div>
                </div>

                <!-- Real File Input Trigger -->
                 <div class="w-full md:w-auto">
                    <button @click="triggerFileUpload(ind.id)" 
                        :class="`w-full md:w-auto px-5 py-2.5 rounded-xl border transition-all flex items-center justify-center gap-2 ${files[ind.id] ? 'bg-green-50 border-green-200 text-green-700' : 'bg-white border-dashed border-gray-300 text-gray-500 hover:border-indigo-400 hover:text-indigo-600'}`">
                        <svg v-if="!files[ind.id]" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"></path></svg>
                        <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
                        <span class="text-sm font-medium truncate max-w-[150px]">{{ files[ind.id] || 'อัปโหลดหลักฐาน' }}</span>
                    </button>
                 </div>
              </div>
            </div>
          </div>
        </div>

        <div class="mt-12 flex justify-end pt-8 border-t border-gray-100">
          <button @click="submit" :disabled="submitting || !timeStatus.isOpen" :class="`px-10 py-4 bg-gray-900 text-white rounded-xl font-bold shadow-xl transition-all transform hover:-translate-y-1 flex items-center ${submitting || !timeStatus.isOpen ? 'opacity-50 cursor-not-allowed' : 'hover:bg-black'}`">
             <span v-if="submitting">กำลังส่งข้อมูล...</span>
             <span v-else class="flex items-center">ยืนยันการส่งแบบประเมิน <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"></path></svg></span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue';
import axios from 'axios';
import Swal from 'sweetalert2';
import { useAuthStore } from '../stores/auth';
import { useRouter } from 'vue-router';

const props = defineProps(['userData', 'topics', 'users']);
const emit = defineEmits(['update:users']);
const authStore = useAuthStore();
const router = useRouter();

const scores = ref(props.userData.selfScore||{});
const files = ref({});
const submitting = ref(false);
const isEditing = ref(false);
const editForm = reactive({ name: '', department: '' });
const timeStatus = reactive({ isOpen: true, title: 'ระบบเปิดให้ประเมิน', desc: 'คุณสามารถส่งแบบประเมินได้ในขณะนี้', color: 'bg-green-50 border-green-200 text-green-700', iconBg: 'bg-green-200' });
const fileInput = ref(null);
const currentIndicatorId = ref(null);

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

onMounted(async () => {
    try {
        const res = await axios.get('http://localhost:3000/api/users/settings');
        const now = new Date();
        const start = res.data.evaluation_start ? new Date(res.data.evaluation_start) : null;
        const end = res.data.evaluation_end ? new Date(res.data.evaluation_end) : null;

        if (start && now < start) {
            timeStatus.isOpen = false;
            timeStatus.title = "ระบบยังไม่เปิด";
            timeStatus.desc = `จะเปิดให้ทำรายการในวันที่ ${start.toLocaleString('th-TH')}`;
            timeStatus.color = "bg-yellow-50 border-yellow-200 text-yellow-700";
            timeStatus.iconBg = "bg-yellow-200";
        } else if (end && now > end) {
            timeStatus.isOpen = false;
            timeStatus.title = "หมดเวลาการประเมิน";
            timeStatus.desc = `สิ้นสุดการทำรายการเมื่อ ${end.toLocaleString('th-TH')}`;
            timeStatus.color = "bg-red-50 border-red-200 text-red-700";
            timeStatus.iconBg = "bg-red-200";
        }
    } catch(err) { console.error(err); }
});

const startEdit = () => { editForm.name = props.userData.name; editForm.department = props.userData.department; isEditing.value = true; };

const saveProfile = async () => {
    try { await axios.put('http://localhost:3000/api/users/profile', { userId: props.userData.id, ...editForm }); props.userData.name = editForm.name; props.userData.department = editForm.department; emit('update:users'); isEditing.value = false; Swal.fire('สำเร็จ', 'อัปเดตข้อมูลแล้ว', 'success'); } catch (e) { Swal.fire('Error', 'Update failed', 'error'); }
};

const deleteAccount = () => { Swal.fire({title:'ลบบัญชี?',icon:'warning',showCancelButton:true,confirmButtonColor:'#d33'}).then(async r=>{if(r.isConfirmed){ try{await axios.post('http://localhost:3000/api/users/delete',{userId:props.userData.id}); authStore.logout(); router.push('/login'); Swal.fire('Deleted','','success');}catch(e){Swal.fire('Error','','error');} }}) };

// New File Upload Logic
const triggerFileUpload = (id) => {
    currentIndicatorId.value = id;
    if (fileInput.value) {
        fileInput.value.click();
    }
};

const handleFileSelected = (event) => {
    const file = event.target.files[0];
    if (file && currentIndicatorId.value) {
        // Here we simulate saving the file name. 
        // In a real app, you'd upload this file via FormData.
        files.value[currentIndicatorId.value] = file.name;
        
        // Reset input for next use
        event.target.value = ''; 
    }
};

const submit = () => {
  Swal.fire({title:'ยืนยันการส่ง?', icon:'warning', showCancelButton:true, confirmButtonColor:'#10b981'}).then(async (res)=>{
    if(res.isConfirmed){
      submitting.value=true;
      try {
          await axios.post('http://localhost:3000/api/users/submit-assessment', { userId: props.userData.id, scores: scores.value });
          emit('update:users');
          props.userData.status = 'submitted';
          Swal.fire('สำเร็จ','บันทึกข้อมูลเข้าสู่ระบบแล้ว','success');
      } catch (err) { Swal.fire('Error', err.response?.data?.message || 'Failed', 'error'); } finally { submitting.value=false; }
    }
  });
}

// PDF Generation Logic (Clean version without graph)
const downloadResultPDF = async () => {
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF();
    const fontUrl = 'https://raw.githubusercontent.com/google/fonts/main/ofl/sarabun/Sarabun-Regular.ttf';
    const fontName = 'Sarabun';

    try {
        const response = await fetch(fontUrl);
        const blob = await response.blob();
        const reader = new FileReader();
        reader.readAsDataURL(blob);
        
        reader.onloadend = function () {
            doc.addFileToVFS('Sarabun-Regular.ttf', reader.result.split(',')[1]);
            doc.addFont('Sarabun-Regular.ttf', fontName, 'normal');
            doc.setFont(fontName);

            doc.setFontSize(22);
            doc.text("ผลการประเมินบุคลากร", 105, 20, null, null, "center");
            
            doc.setFontSize(12);
            doc.text(`ชื่อ-สกุล: ${props.userData.name}`, 15, 35);
            doc.text(`แผนกวิชา: ${props.userData.department}`, 15, 42);
            doc.text(`วันที่ออกรายงาน: ${new Date().toLocaleString('th-TH')}`, 15, 49);

            let totalScore = 0;
            let maxScore = 0;
            const tableRows = [];

            props.topics.forEach(topic => {
                topic.indicators.forEach(ind => {
                    const score = props.userData.evaluatorScore?.[ind.id] || 0;
                    totalScore += Number(score);
                    maxScore += 5;
                    tableRows.push([ind.name, `${score} / 5`]);
                });
            });

            doc.autoTable({
                head: [['ตัวชี้วัด', 'คะแนน']],
                body: tableRows,
                startY: 60,
                styles: { font: fontName, fontSize: 10, cellPadding: 3 },
                headStyles: { fillColor: [79, 70, 229], fontStyle: 'normal' }
            });

            const finalY = doc.lastAutoTable.finalY + 15;
            const percent = maxScore > 0 ? (totalScore / maxScore) * 100 : 0;
            const resultText = percent >= 60 ? "ผ่านการประเมิน" : "ไม่ผ่านการประเมิน";

            if (percent >= 60) doc.setTextColor(0, 128, 0); else doc.setTextColor(255, 0, 0);

            doc.setFontSize(14);
            doc.text(`คะแนนรวม: ${totalScore} / ${maxScore} (${percent.toFixed(2)}%)`, 15, finalY);
            doc.setFont(fontName, 'normal'); 
            doc.text(`ผลสรุป: ${resultText}`, 15, finalY + 8);

            doc.save(`ผลการประเมิน_${props.userData.name}.pdf`);
        };
    } catch (e) { alert("Error generating PDF"); }
};
</script>
<style>
@keyframes bounce-slow { 0%, 100% { transform: translateY(-5%); } 50% { transform: translateY(5%); } }
.animate-bounce-slow { animation: bounce-slow 2s infinite; }
</style>
"""

# ==========================================
# EXECUTION
# ==========================================
create_file(os.path.join(FRONTEND_SRC, "components", "UserDashboard.vue"), user_dashboard_vue)

print("✅ Updated UserDashboard: Real File Picker + Dropdown Department!")