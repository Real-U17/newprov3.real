<template>
  <div class="max-w-5xl mx-auto px-4 fade-in py-8 font-sarabun">
    <input type="file" ref="fileInput" class="hidden" @change="handleFileSelected" accept=".pdf,.jpg,.png,.jpeg" />
    
    <div v-if="userData.status === 'submitted' || userData.status === 'completed'" class="bg-white rounded-3xl shadow-xl p-12 text-center border-t-8 border-green-500 mt-4 relative overflow-hidden">
      <div class="mb-6">
        <svg class="w-24 h-24 mx-auto text-green-500 opacity-20" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path></svg>
      </div>
      <h2 class="text-3xl font-extrabold text-gray-800 mb-4">ส่งแบบประเมินเรียบร้อยแล้ว</h2>
      <p class="text-lg text-gray-600 mb-8 max-w-lg mx-auto">ข้อมูลของคุณถูกบันทึกเข้าสู่ระบบอย่างปลอดภัย</p>
      
      <div class="inline-flex items-center bg-green-50 px-6 py-3 rounded-full text-green-700 font-bold border border-green-200">
         <span class="w-2 h-2 bg-green-500 rounded-full mr-3 animate-pulse"></span>
         สถานะปัจจุบัน: {{ statusMap[userData.status] || userData.status }}
      </div>

       <button v-if="userData.status === 'completed'" @click="downloadResultPDF" class="mt-8 mx-auto flex items-center bg-indigo-600 hover:bg-indigo-700 text-white px-8 py-3 rounded-xl font-bold shadow-lg transition transform hover:-translate-y-1">
         <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path></svg>
         ดาวน์โหลดผลการประเมิน (PDF)
       </button>
    </div>

    <div v-else class="bg-white rounded-3xl shadow-xl shadow-indigo-100/50 overflow-hidden border border-gray-100 relative">
      
      <div v-if="isTimeExpired" class="absolute inset-0 bg-gray-50/80 backdrop-blur-sm z-50 flex flex-col items-center justify-center text-center p-8">
          <div class="bg-white p-8 rounded-3xl shadow-2xl max-w-md border-2 border-red-100">
              <div class="w-20 h-20 bg-red-100 rounded-full flex items-center justify-center mx-auto mb-6 text-red-500">
                  <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
              </div>
              <h3 class="text-2xl font-bold text-gray-800 mb-2">หมดเวลาการประเมิน</h3>
              <p class="text-gray-500 mb-6">ขณะนี้ระบบปิดรับการส่งแบบประเมินแล้ว กรุณาติดต่อผู้ดูแลระบบหากมีข้อสงสัย</p>
              <div class="text-sm font-bold text-red-600 bg-red-50 py-2 px-4 rounded-lg inline-block">
                  ปิดระบบเมื่อ: {{ formatDateThai(settings.end) }}
              </div>
          </div>
      </div>

      <div class="bg-gradient-to-r from-indigo-600 to-purple-600 px-8 py-8 text-white flex flex-col md:flex-row justify-between items-center gap-4">
         <div>
             <h2 class="text-3xl font-bold">แบบประเมินตนเอง</h2>
             <p class="text-indigo-100 text-sm mt-1">กรุณากรอกคะแนนและแนบหลักฐานให้ครบถ้วน</p>
         </div>
         <div class="text-right">
             <span class="bg-white/20 px-4 py-2 rounded-lg text-sm font-medium backdrop-blur-sm border border-white/10">
                 ปิดรับ: {{ formatDateThai(settings.end) }}
             </span>
         </div>
      </div>

      <div class="p-8 md:p-10 space-y-10">
        
        <div class="bg-indigo-50/50 p-6 rounded-2xl border border-indigo-100 flex flex-col md:flex-row items-center gap-6">
            <div class="w-16 h-16 bg-white rounded-full flex items-center justify-center text-2xl font-bold text-indigo-600 shadow-md">
                {{ userData.name.charAt(0) }}
            </div>
            <div class="flex-1 text-center md:text-left">
                <h3 class="text-xl font-bold text-gray-800">{{ userData.name }}</h3>
                <p class="text-gray-500">{{ userData.department }} | {{ roleMap[userData.role] || userData.role }}</p>
            </div>
        </div>
        
        <div v-for="(topic, idx) in topics" :key="topic.id" class="space-y-6">
          <div class="flex items-center gap-4 border-b border-gray-100 pb-4">
              <span class="flex items-center justify-center w-10 h-10 rounded-xl bg-indigo-600 text-white font-bold shadow-lg shadow-indigo-200">{{ idx + 1 }}</span>
              <h3 class="text-xl font-bold text-gray-800">{{ topic.name }}</h3>
          </div>
          <div class="grid gap-6">
            <div v-for="ind in topic.indicators" :key="ind.id" class="bg-white p-6 rounded-2xl border border-gray-200 hover:border-indigo-300 hover:shadow-lg transition-all duration-300 group relative">
              
              <div class="flex justify-between items-start mb-6">
                <div class="pr-4">
                    <span class="font-bold text-gray-800 text-lg block mb-2">{{ ind.name }}</span>
                    <span class="text-sm text-gray-500 font-medium bg-gray-50 px-3 py-1.5 rounded-lg inline-block">{{ ind.description || ind.desc }}</span>
                </div>
                <span class="shrink-0 text-xs font-bold bg-indigo-50 text-indigo-700 px-3 py-1.5 rounded-lg border border-indigo-100">Weight {{ ind.weight }}%</span>
              </div>

              <div class="bg-gray-50/50 p-5 rounded-xl border border-gray-100 flex flex-col xl:flex-row items-center gap-6 justify-between">
                
                <div class="flex flex-col items-center xl:items-start gap-3 w-full xl:w-auto">
                    <span class="text-xs font-bold text-gray-400 uppercase tracking-wider">คะแนนประเมินตนเอง</span>
                    <div class="flex gap-2">
                      <button v-for="s in 5" :key="s" @click="scores[ind.id]=s" 
                        :class="`w-12 h-12 rounded-xl font-bold text-lg transition-all transform hover:scale-105 ${scores[ind.id]===s?'bg-indigo-600 text-white shadow-lg shadow-indigo-200 ring-2 ring-indigo-600 ring-offset-2':'bg-white text-gray-400 border border-gray-200 hover:border-indigo-300 hover:text-indigo-500'}`">
                        {{s}}
                      </button>
                    </div>
                </div>

                 <div class="hidden xl:block w-px h-16 bg-gray-200"></div>

                 <div class="w-full xl:w-auto flex-1 flex flex-col items-center xl:items-end gap-2">
                     <span class="text-xs font-bold text-gray-400 uppercase tracking-wider w-full text-center xl:text-right">หลักฐานประกอบ</span>
                    <div class="flex flex-col sm:flex-row gap-3 w-full justify-end">
                        <button @click="triggerFileUpload(ind.id)" 
                            :class="`px-5 py-2.5 rounded-xl border transition-all flex items-center justify-center gap-2 w-full sm:w-auto ${userData.evidence?.[ind.id] ? 'bg-green-50 border-green-200 text-green-700 hover:bg-green-100' : 'bg-white border-dashed border-gray-300 text-gray-500 hover:border-indigo-400 hover:text-indigo-600 hover:bg-indigo-50'}`">
                            <svg v-if="!userData.evidence?.[ind.id]" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path></svg>
                            <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                            <span class="text-sm font-bold">
                                {{ userData.evidence?.[ind.id] ? 'เปลี่ยนไฟล์แนบ' : 'อัปโหลดไฟล์' }}
                            </span>
                        </button>
                        
                        <a v-if="userData.evidence?.[ind.id]" :href="`http://localhost:3000${userData.evidence[ind.id]}`" target="_blank" 
                           class="px-5 py-2.5 rounded-xl border border-indigo-100 text-indigo-600 bg-indigo-50 hover:bg-indigo-100 transition-all flex items-center justify-center gap-2 text-sm font-bold w-full sm:w-auto">
                           <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"></path></svg>
                           ดูไฟล์
                        </a>
                    </div>
                 </div>
              </div>
            </div>
          </div>
        </div>

        <div class="mt-12 flex flex-col md:flex-row justify-between items-center pt-8 border-t border-gray-100 gap-4">
          <div class="text-sm text-gray-500">
              <p>• กรุณาตรวจสอบความถูกต้องก่อนยืนยัน</p>
              <p>• หากส่งแล้วจะไม่สามารถแก้ไขได้</p>
          </div>
          <button @click="submit" :disabled="submitting || isTimeExpired" 
            :class="`px-10 py-4 rounded-xl font-bold shadow-xl transition flex items-center gap-3 text-lg ${submitting || isTimeExpired ? 'bg-gray-300 text-gray-500 cursor-not-allowed' : 'bg-gray-900 text-white hover:bg-black hover:shadow-2xl hover:-translate-y-1'}`">
            <svg v-if="submitting" class="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
            <span>{{ submitting ? 'กำลังบันทึก...' : 'ยืนยันการส่งแบบประเมิน' }}</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue';
import axios from 'axios';
import Swal from 'sweetalert2';
import { useAuthStore } from '../stores/auth';

const props = defineProps(['userData', 'topics', 'users']);
const emit = defineEmits(['update:users']);
const authStore = useAuthStore();

// State
const scores = ref(props.userData.selfScore || {});
const submitting = ref(false);
const fileInput = ref(null);
const currentIndicatorId = ref(null);
const settings = ref({ start: null, end: null });
const isTimeExpired = ref(false);

// Maps
const roleMap = { 'admin': 'ผู้ดูแลระบบ', 'user': 'ครูผู้รับการประเมิน', 'evaluator': 'กรรมการประเมิน' };
const statusMap = { 'pending': 'ยังไม่ส่ง', 'submitted': 'รอตรวจ', 'completed': 'เสร็จสมบูรณ์' };

// Helpers
const formatDateThai = (d) => d ? new Date(d).toLocaleString('th-TH', { dateStyle: 'medium', timeStyle: 'short' }) : 'ไม่กำหนด';

// Check Time Logic
const checkTimeStatus = async () => {
    try {
        const res = await axios.get('http://localhost:3000/api/users/settings');
        if(res.data) {
            settings.value.start = res.data.evaluation_start;
            settings.value.end = res.data.evaluation_end;

            if (settings.value.end) {
                const now = new Date();
                const end = new Date(settings.value.end);
                if (now > end) {
                    isTimeExpired.value = true;
                }
            }
        }
    } catch (e) { console.error('Time check error', e); }
};

onMounted(() => {
    checkTimeStatus();
});

// File Upload Logic
const triggerFileUpload = (id) => {
    if(isTimeExpired.value) return Swal.fire('หมดเวลา', 'ไม่สามารถอัปโหลดไฟล์ได้เนื่องจากหมดเวลาการประเมินแล้ว', 'warning');
    currentIndicatorId.value = id;
    if (fileInput.value) fileInput.value.click();
};

const handleFileSelected = async (event) => {
    const file = event.target.files[0];
    if (file && currentIndicatorId.value) {
        if (file.size > 5 * 1024 * 1024) {
            Swal.fire('ขนาดไฟล์เกิน', 'กรุณาอัปโหลดไฟล์ขนาดไม่เกิน 5MB', 'warning');
            event.target.value = '';
            return;
        }

        const formData = new FormData();
        formData.append('file', file);
        formData.append('userId', props.userData.id);
        formData.append('indicatorId', currentIndicatorId.value);

        try {
            const res = await axios.post('http://localhost:3000/api/users/upload-evidence', formData, {
                headers: { 'Content-Type': 'multipart/form-data' }
            });
            
            if(!props.userData.evidence) props.userData.evidence = {};
            props.userData.evidence[currentIndicatorId.value] = res.data.filePath;
            
            Swal.fire({
                icon: 'success',
                title: 'อัปโหลดเรียบร้อย',
                toast: true,
                position: 'bottom-end',
                showConfirmButton: false,
                timer: 2000,
                background: '#ecfdf5',
                color: '#065f46'
            });
        } catch (err) {
            console.error(err);
            Swal.fire('ผิดพลาด', 'ไม่สามารถอัปโหลดไฟล์ได้', 'error');
        }
        event.target.value = ''; 
    }
};

// Submit Logic
const submit = () => {
  if(isTimeExpired.value) {
      Swal.fire('หมดเวลา', 'ไม่สามารถส่งแบบประเมินได้', 'error');
      return;
  }

  Swal.fire({
      title: 'ยืนยันการส่งแบบประเมิน?',
      text: "เมื่อส่งแล้วจะไม่สามารถแก้ไขข้อมูลได้อีก",
      icon: 'question',
      showCancelButton: true,
      confirmButtonColor: '#111827',
      cancelButtonColor: '#9ca3af',
      confirmButtonText: 'ยืนยันส่งข้อมูล',
      cancelButtonText: 'ตรวจสอบอีกครั้ง'
  }).then(async (res)=>{
    if(res.isConfirmed){
      submitting.value=true;
      try {
          await axios.post('http://localhost:3000/api/users/submit-assessment', { 
              userId: props.userData.id, 
              scores: scores.value 
          });
          
          emit('update:users');
          props.userData.status = 'submitted';
          
          Swal.fire({
              title: 'ส่งสำเร็จ!',
              text: 'ระบบได้รับข้อมูลของท่านเรียบร้อยแล้ว',
              icon: 'success',
              confirmButtonColor: '#10b981'
          });
      } catch (err) { 
          const msg = err.response?.data?.message || 'เกิดข้อผิดพลาดในการส่งข้อมูล';
          Swal.fire('ไม่สำเร็จ', msg, 'error'); 
      } finally { 
          submitting.value=false; 
      }
    }
  });
}

// PDF Logic
const loadThaiFont = async (doc) => {
    const fontUrl = 'https://raw.githubusercontent.com/google/fonts/main/ofl/sarabun/Sarabun-Regular.ttf';
    const response = await fetch(fontUrl);
    const blob = await response.blob();
    return new Promise((resolve) => {
        const reader = new FileReader();
        reader.readAsDataURL(blob);
        reader.onloadend = function () {
            doc.addFileToVFS('Sarabun-Regular.ttf', reader.result.split(',')[1]);
            doc.addFont('Sarabun-Regular.ttf', 'Sarabun', 'normal');
            doc.setFont('Sarabun');
            resolve();
        };
    });
};

// >>>>>>>>>> UPDATED PDF FUNCTION <<<<<<<<<<
const downloadResultPDF = async () => {
    try {
        const { jsPDF } = window.jspdf;
        const doc = new jsPDF();
        await loadThaiFont(doc);

        // 1. คำนวณคะแนนรวมและสถานะผ่าน/ไม่ผ่าน
        let totalScore = 0;
        let totalMaxScore = 0;
        
        props.topics.forEach(topic => {
            topic.indicators.forEach(ind => {
                const evaluatorScore = parseInt(props.userData.evaluatorScore?.[ind.id] || 0);
                totalScore += evaluatorScore;
                totalMaxScore += 5; // สมมติคะแนนเต็มข้อละ 5
            });
        });

        const percentage = totalMaxScore > 0 ? (totalScore / totalMaxScore) * 100 : 0;
        const isPassed = percentage >= 60; // เกณฑ์ผ่าน 60%
        const resultText = isPassed ? 'ผ่านการประเมิน' : 'ไม่ผ่านการประเมิน';
        const currentDateTime = new Date().toLocaleString('th-TH', { 
            dateStyle: 'long', 
            timeStyle: 'medium' 
        });

        // 2. ส่วนหัวกระดาษ
        doc.setFontSize(20);
        doc.text(`ผลการประเมิน: ${props.userData.name}`, 14, 20);
        
        doc.setFontSize(14);
        doc.text(`แผนก: ${props.userData.department} | สถานะ: ${statusMap[props.userData.status]}`, 14, 28);
        
        doc.setFontSize(12);
        doc.text(`วันที่ออกรายงาน: ${currentDateTime}`, 14, 35);

        // 3. ตารางคะแนน
        const tableColumn = ["หัวข้อ", "ตัวชี้วัด", "ตนเอง", "กรรมการ"];
        const tableRows = [];

        props.topics.forEach(topic => {
            tableRows.push([{ content: topic.name, colSpan: 4, styles: { fillColor: [245, 245, 245], fontStyle: 'bold' } }]);
            topic.indicators.forEach(ind => {
                tableRows.push([
                    '',
                    ind.name, 
                    scores.value[ind.id] || '-', 
                    props.userData.evaluatorScore?.[ind.id] || '-'
                ]);
            });
        });

        doc.autoTable({
            head: [tableColumn],
            body: tableRows,
            startY: 40,
            styles: { font: 'Sarabun', fontStyle: 'normal' },
            theme: 'grid'
        });

        // 4. สรุปผลท้ายตาราง
        const finalY = doc.lastAutoTable.finalY + 10;
        doc.setFontSize(14);
        doc.text(`คะแนนรวม: ${totalScore} / ${totalMaxScore} (${percentage.toFixed(2)}%)`, 14, finalY);
        
        // เปลี่ยนสีข้อความตามผลลัพธ์
        if (isPassed) doc.setTextColor(0, 128, 0); // สีเขียว
        else doc.setTextColor(255, 0, 0); // สีแดง
        
        doc.text(`สรุปผล: ${resultText}`, 14, finalY + 8);
        doc.setTextColor(0, 0, 0); // คืนค่าสีดำ

        doc.save(`Assessment_Result_${props.userData.name}.pdf`);

    } catch (err) {
        console.error(err);
        Swal.fire('Error', 'ไม่สามารถดาวน์โหลด PDF ได้', 'error');
    }
};
</script>