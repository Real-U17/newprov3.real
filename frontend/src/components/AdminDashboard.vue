<template>
  <div class="flex h-[calc(100vh-4rem)] bg-slate-50 font-sarabun overflow-hidden">
    <!-- Sidebar -->
    <aside class="w-72 bg-white border-r border-slate-200 flex-shrink-0 z-20 flex flex-col shadow-xl">
      <div class="p-6">
        <h3 class="text-xs font-extrabold text-slate-400 tracking-wider uppercase mb-6 pl-2">เมนูหลัก</h3>
        <nav class="space-y-2">
          <button @click="activeTab='overview'" :class="`w-full flex items-center px-4 py-3.5 rounded-xl transition-all duration-300 group ${activeTab==='overview'?'bg-indigo-600 text-white shadow-lg shadow-indigo-200':'text-slate-600 hover:bg-slate-50 hover:text-slate-900'}`">
            <svg class="w-6 h-6 mr-3 transition-transform group-hover:scale-110" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V2z"></path></svg>
            <span class="font-bold text-sm">ภาพรวมระบบ</span>
          </button>
          <button @click="activeTab='criteria'" :class="`w-full flex items-center px-4 py-3.5 rounded-xl transition-all duration-300 group ${activeTab==='criteria'?'bg-indigo-600 text-white shadow-lg shadow-indigo-200':'text-slate-600 hover:bg-slate-50 hover:text-slate-900'}`">
             <svg class="w-6 h-6 mr-3 transition-transform group-hover:scale-110" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"></path></svg>
             <span class="font-bold text-sm">จัดการเกณฑ์การประเมิน</span>
          </button>
          <button @click="activeTab='settings'" :class="`w-full flex items-center px-4 py-3.5 rounded-xl transition-all duration-300 group ${activeTab==='settings'?'bg-indigo-600 text-white shadow-lg shadow-indigo-200':'text-slate-600 hover:bg-slate-50 hover:text-slate-900'}`">
            <svg class="w-6 h-6 mr-3 transition-transform group-hover:scale-110" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"></path></svg>
            <span class="font-bold text-sm">ตั้งค่าช่วงเวลา</span>
          </button>
        </nav>
      </div>
    </aside>

    <!-- Content Area -->
    <main class="flex-1 overflow-y-auto relative scroll-smooth">
      <div class="max-w-7xl mx-auto p-8 fade-in min-h-full">
      
      <!-- TAB: OVERVIEW -->
      <div v-if="activeTab === 'overview'" class="space-y-8">
        <div class="flex flex-col md:flex-row justify-between items-end md:items-center gap-4 mb-2">
            <div>
                <h2 class="text-3xl font-extrabold text-slate-800">ภาพรวมระบบ</h2>
                <p class="text-slate-500 mt-1">ติดตามสถานะการประเมินและจัดการข้อมูลบุคลากร</p>
            </div>
            <button @click="showAddUser=!showAddUser" class="bg-indigo-600 hover:bg-indigo-700 text-white px-6 py-3 rounded-xl shadow-xl shadow-indigo-200 transition-all transform hover:-translate-y-1 font-bold flex items-center">
                <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path></svg>
                เพิ่มผู้ใช้งานใหม่
            </button>
        </div>

        <!-- Stats Cards -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div v-for="(s,i) in statsDisplay" :key="i" class="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:shadow-lg transition-all relative overflow-hidden group cursor-default">
             <div class="absolute right-0 top-0 w-24 h-24 bg-slate-50 rounded-bl-full -mr-4 -mt-4 transition-colors group-hover:bg-indigo-50"></div>
             <div class="relative z-10">
                 <div class="flex items-center justify-between mb-4">
                     <h3 class="text-slate-500 text-xs font-bold uppercase tracking-wider">{{s.label}}</h3>
                     <span :class="`p-2 rounded-lg ${s.bgIcon} ${s.textIcon}`"><svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path></svg></span>
                 </div>
                 <div class="flex items-baseline">
                     <p class="text-4xl font-black text-slate-800">{{s.value}}</p>
                     <span class="ml-2 text-xs font-medium text-slate-400" v-if="i<3">คน</span>
                     <span class="ml-2 text-xs font-medium text-slate-400" v-else>คะแนน</span>
                 </div>
             </div>
          </div>
        </div>

        <!-- Add User Modal -->
        <div v-if="showAddUser" class="fixed inset-0 bg-slate-900/50 backdrop-blur-sm z-50 flex items-center justify-center p-4 fade-in">
            <div class="bg-white rounded-2xl shadow-2xl w-full max-w-lg overflow-hidden">
                <!-- (Form content omitted for brevity, same as previous) -->
                <div class="bg-indigo-600 px-6 py-4 flex justify-between items-center text-white">
                    <h3 class="font-bold text-lg">เพิ่มผู้ใช้งาน</h3>
                    <button @click="showAddUser=false" class="text-white/80 hover:text-white">✕</button>
                </div>
                <div class="p-6">
                    <form @submit.prevent="add" class="space-y-4">
                        <input v-model="newUser.name" class="w-full border p-2.5 rounded-lg" placeholder="ชื่อ-นามสกุล" required>
                        <input v-model="newUser.username" class="w-full border p-2.5 rounded-lg" placeholder="Username" required>
                         <select v-model="newUser.department" class="w-full border p-2.5 rounded-lg bg-white" required>
                             <option value="" disabled>เลือกแผนก</option>
                             <option v-for="dept in departments" :key="dept" :value="dept">{{ dept }}</option>
                         </select>
                         <select v-model="newUser.role" class="w-full border p-2.5 rounded-lg bg-white">
                             <option value="user">ครูผู้รับการประเมิน</option>
                             <option value="evaluator">กรรมการประเมิน</option>
                             <option value="admin">ผู้ดูแลระบบ</option>
                         </select>
                        <div class="flex justify-end gap-3 pt-4 border-t mt-4">
                            <button type="button" @click="showAddUser=false" class="px-5 py-2.5 text-slate-500 hover:bg-slate-100 rounded-lg">ยกเลิก</button>
                            <button class="bg-indigo-600 text-white px-6 py-2.5 rounded-lg hover:bg-indigo-700 font-bold shadow-md">บันทึก</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>

        <!-- User Detail Modal (RESTORED & FIXED) -->
        <div v-if="selectedUser" class="fixed inset-0 bg-slate-900/50 backdrop-blur-sm z-50 flex items-center justify-center p-4 fade-in">
             <div class="bg-white rounded-2xl shadow-2xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
                <div class="bg-indigo-600 px-6 py-4 flex justify-between items-center text-white sticky top-0 z-10">
                    <div>
                        <h3 class="font-bold text-lg">{{ selectedUser.name }}</h3>
                        <p class="text-xs text-indigo-100">{{ selectedUser.department }}</p>
                    </div>
                    <button @click="selectedUser=null" class="text-white/80 hover:text-white">✕</button>
                </div>
                <div class="p-6 space-y-6">
                    <!-- Status -->
                    <div class="flex items-center justify-between bg-slate-50 p-4 rounded-xl border border-slate-100">
                        <div>
                            <span class="text-xs font-bold text-slate-400 uppercase">สถานะปัจจุบัน</span>
                            <div class="flex items-center mt-1">
                                <span :class="`w-2.5 h-2.5 rounded-full mr-2 ${selectedUser.status==='completed'?'bg-green-500':selectedUser.status==='submitted'?'bg-yellow-500':'bg-slate-400'}`"></span>
                                <span class="font-bold text-slate-700">{{ statusMap[selectedUser.status] || selectedUser.status }}</span>
                            </div>
                        </div>
                        <button v-if="selectedUser.status === 'completed'" @click="generateUserPDF(selectedUser)" class="flex items-center bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg text-sm font-bold shadow transition">
                            <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                            ดาวน์โหลด PDF
                        </button>
                    </div>
                    
                    <!-- Scores -->
                    <div v-for="topic in topics" :key="topic.id" class="border border-slate-100 rounded-xl overflow-hidden">
                        <div class="bg-slate-50 px-4 py-2 font-bold text-slate-700 text-sm border-b border-slate-100">{{ topic.name }}</div>
                        <div class="divide-y divide-slate-100">
                            <div v-for="ind in topic.indicators" :key="ind.id" class="p-3 flex justify-between items-center text-sm hover:bg-slate-50 transition">
                                <span class="text-slate-600">{{ ind.name }}</span>
                                <div class="flex gap-3 items-center">
                                    <a v-if="selectedUser.evidence?.[ind.id]" :href="`http://localhost:3000${selectedUser.evidence[ind.id]}`" target="_blank" class="text-xs text-indigo-500 hover:underline mr-2 flex items-center"><svg class="w-3 h-3 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"></path></svg>ไฟล์แนบ</a>
                                    <span class="bg-blue-50 text-blue-700 px-2 py-1 rounded text-xs font-medium border border-blue-100">ตนเอง: {{ selectedUser.selfScore?.[ind.id] || '-' }}</span>
                                    <span class="bg-green-50 text-green-700 px-2 py-1 rounded text-xs font-bold border border-green-100">กก.: {{ selectedUser.evaluatorScore?.[ind.id] || '-' }}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="p-4 border-t border-slate-100 flex justify-end bg-slate-50 rounded-b-2xl">
                    <button @click="selectedUser=null" class="bg-white border border-slate-200 text-slate-600 px-4 py-2 rounded-lg hover:bg-slate-50 font-medium transition shadow-sm">ปิดหน้าต่าง</button>
                </div>
             </div>
        </div>

        <div class="flex flex-col xl:flex-row gap-8">
            <div class="flex-1 bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden flex flex-col">
                <div class="px-6 py-5 border-b border-slate-100 flex justify-between items-center bg-white">
                    <h3 class="font-bold text-slate-800 text-lg">รายชื่อบุคลากร</h3>
                </div>
                <div class="overflow-x-auto">
                    <table class="min-w-full divide-y divide-slate-100">
                        <thead class="bg-slate-50/50"><tr><th class="px-6 py-4 text-left text-xs font-bold text-slate-500">ชื่อ-สกุล</th><th class="px-6 py-4 text-left text-xs font-bold text-slate-500">สถานะ</th><th class="px-6 py-4 text-right text-xs font-bold text-slate-500">จัดการ</th></tr></thead>
                        <tbody class="divide-y divide-slate-50">
                            <tr v-for="u in users" :key="u.id" class="hover:bg-indigo-50/10 transition duration-150">
                                <td class="px-6 py-4"><div class="font-bold text-slate-800 text-sm">{{u.name}}</div><div class="text-xs text-slate-500">{{u.department}}</div></td>
                                <td class="px-6 py-4"><span v-if="u.role==='user'" :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold border ${u.status==='completed'?'bg-green-50 text-green-700 border-green-200':u.status==='submitted'?'bg-yellow-50 text-yellow-700 border-yellow-200':'bg-slate-50 text-slate-500 border-slate-200'}`">{{statusMap[u.status]||'-'}}</span><span v-else class="text-slate-300">-</span></td>
                                <td class="px-6 py-4 text-right flex justify-end gap-2 items-center">
                                    <button @click="viewDetail(u)" class="text-indigo-600 hover:bg-indigo-50 px-3 py-1.5 rounded-lg transition text-xs font-bold flex items-center border border-indigo-100">ดูรายละเอียด</button>
                                    <button @click="del(u.id)" class="text-slate-400 hover:text-red-600 transition p-2 rounded-lg hover:bg-red-50"><svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg></button>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Side Panel -->
            <div class="xl:w-80 flex-shrink-0 space-y-6">
                <!-- PDF Download -->
                <div class="bg-gradient-to-br from-indigo-600 to-purple-700 rounded-2xl shadow-lg p-6 text-white relative overflow-hidden group">
                    <h3 class="font-bold text-lg mb-2 relative z-10">สรุปผลภาพรวม</h3>
                    <button @click="generatePDF" class="w-full bg-white text-indigo-700 py-3 rounded-xl text-sm font-bold shadow-md hover:shadow-xl hover:bg-indigo-50 transition flex items-center justify-center gap-2 relative z-10">ดาวน์โหลด PDF รวม</button>
                </div>
            </div>
        </div>
      </div>

      <!-- CRITERIA & SETTINGS Tabs (Same as before) -->
      <div v-if="activeTab === 'criteria'" class="max-w-6xl mx-auto space-y-8">
         <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div><h2 class="text-3xl font-extrabold text-slate-800">จัดการเกณฑ์การประเมิน</h2></div>
            <button @click="openAddTopic" class="bg-indigo-600 hover:bg-indigo-700 text-white px-6 py-3 rounded-xl shadow-lg transition font-bold">+ เพิ่มหัวข้อหลัก</button>
         </div>
         <div class="grid grid-cols-1 gap-8">
            <div v-for="(topic, index) in topics" :key="topic.id" class="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
                <div class="bg-slate-50/50 px-8 py-5 border-b border-slate-100 flex justify-between items-center">
                    <h3 class="font-bold text-xl text-slate-800">{{ topic.name }}</h3>
                    <div class="flex gap-2"><button @click="openAddIndicator(topic.id)" class="px-3 py-1.5 bg-white border rounded text-xs font-bold text-slate-600">+ เพิ่มตัวชี้วัด</button><button @click="deleteTopic(topic.id)" class="text-slate-400 hover:text-red-500 p-2">ลบ</button></div>
                </div>
                <div class="p-4"><ul class="space-y-2"><li v-for="(ind, i) in topic.indicators" :key="ind.id" class="p-4 hover:bg-slate-50 rounded-xl border border-transparent hover:border-slate-100 flex justify-between items-center"><div><h4 class="font-bold text-slate-700">{{ ind.name }}</h4><p class="text-sm text-slate-500">{{ ind.description }}</p></div><div class="flex items-center gap-4"><span class="text-xs font-bold text-indigo-600 bg-indigo-50 px-2 py-1 rounded">Weight {{ ind.weight }}%</span><button @click="deleteIndicator(ind.id)" class="text-slate-300 hover:text-red-500">ลบ</button></div></li></ul></div>
            </div>
         </div>
      </div>
      
      <div v-if="activeTab === 'settings'" class="max-w-4xl mx-auto py-6">
        <div class="bg-white rounded-3xl shadow-xl border border-slate-100 overflow-hidden">
            <div class="bg-slate-900 px-10 py-12 text-white"><h2 class="text-3xl font-extrabold">ตั้งค่าเวลาการประเมิน</h2></div>
            <div class="p-12">
                <div class="grid grid-cols-1 md:grid-cols-2 gap-12">
                    <div><label class="block text-sm font-bold text-slate-700 mb-2">วันเริ่มต้น</label><input v-model="settings.start" type="datetime-local" class="w-full bg-slate-50 border-2 rounded-xl p-3"><p class="mt-2 text-sm text-green-600">{{formatDateThai(settings.start)}}</p></div>
                    <div><label class="block text-sm font-bold text-slate-700 mb-2">วันสิ้นสุด</label><input v-model="settings.end" type="datetime-local" class="w-full bg-slate-50 border-2 rounded-xl p-3"><p class="mt-2 text-sm text-red-600">{{formatDateThai(settings.end)}}</p></div>
                </div>
                <div class="mt-12 flex justify-end"><button @click="saveSettings" class="bg-indigo-600 text-white px-10 py-4 rounded-xl font-bold hover:bg-indigo-700">บันทึก</button></div>
            </div>
        </div>
      </div>
      
      </div>
    </main>
  </div>
</template>
<script setup>
import { ref, computed, onMounted } from 'vue';
import axios from 'axios';
import Swal from 'sweetalert2';

// รับ Props และ Emits
const props = defineProps(['users', 'topics']);
const emit = defineEmits(['update:users', 'update:topics']);

// State Variables
const activeTab = ref('overview');
const showAddUser = ref(false);
const selectedUser = ref(null);
const newUser = ref({name:'', username:'', department:'', role:'user'});
const stats = ref({ total:0, pending:0, completed:0, avgScore:'0.00' });
const settings = ref({ start: '', end: '' });

// Maps
const roleMap = { 'admin': 'ผู้ดูแล', 'user': 'ครู', 'evaluator': 'กรรมการ' };
const statusMap = { 'pending': 'ยังไม่ส่ง', 'submitted': 'รอตรวจ', 'completed': 'เสร็จสมบูรณ์' };
const departments = ['เทคโนโลยีสารสนเทศ','คอมพิวเตอร์ธุรกิจ','การบัญชี','การตลาด','ช่างยนต์','ช่างไฟฟ้า','อิเล็กทรอนิกส์','ก่อสร้าง','สถาปัตยกรรม','สามัญสัมพันธ์'];

// Computed Stats
const statsDisplay = computed(() => [
  { label: 'ทั้งหมด', value: stats.value.total, bgIcon:'bg-blue-100', textIcon:'text-blue-600' }, 
  { label: 'รอตรวจ', value: stats.value.pending, bgIcon:'bg-yellow-100', textIcon:'text-yellow-600' }, 
  { label: 'เสร็จสิ้น', value: stats.value.completed, bgIcon:'bg-green-100', textIcon:'text-green-600' }, 
  { label: 'คะแนนเฉลี่ย', value: stats.value.avgScore, bgIcon:'bg-indigo-100', textIcon:'text-indigo-600' }
]);

// Helper Functions
const formatDateThai = (d) => d ? new Date(d).toLocaleString('th-TH') : '-';

// API Calls
const fetchStats = async () => { try { const res = await axios.get('http://localhost:3000/api/users/stats'); stats.value = res.data; } catch(e){} };

onMounted(async () => { 
  fetchStats(); 
  try { 
    const res = await axios.get('http://localhost:3000/api/users/settings'); 
    if(res.data) settings.value = { start: res.data.evaluation_start, end: res.data.evaluation_end }; 
  } catch(e){} 
});

// User Management
const add = async () => { try { await axios.post('http://localhost:3000/api/users/create', newUser.value); Swal.fire('Saved','','success'); showAddUser.value=false; emit('update:users'); fetchStats(); } catch(e){} };
const del = async (id) => { if(confirm('Delete?')) { await axios.post('http://localhost:3000/api/users/delete', { userId: id }); emit('update:users'); fetchStats(); } };
const saveSettings = async () => { try { await axios.post('http://localhost:3000/api/users/settings', settings.value); Swal.fire('Saved','','success'); } catch(e){} };

// Topic & Indicator Management
const openAddTopic = async () => { const { value: name } = await Swal.fire({ input: 'text', title: 'ชื่อหัวข้อ' }); if(name) { await axios.post('http://localhost:3000/api/users/topics', { name }); emit('update:topics'); } };
const openAddIndicator = async (topicId) => { const { value: val } = await Swal.fire({ title: 'เพิ่มตัวชี้วัด', html: '<input id="i1" class="swal2-input" placeholder="ชื่อ"><input id="i2" class="swal2-input" placeholder="คำอธิบาย"><input id="i3" type="number" class="swal2-input" placeholder="น้ำหนัก">', preConfirm: () => [document.getElementById('i1').value, document.getElementById('i2').value, document.getElementById('i3').value] }); if(val) { await axios.post('http://localhost:3000/api/users/indicators', { topicId, name: val[0], description: val[1], weight: val[2] }); emit('update:topics'); } };
const deleteTopic = async (id) => { if(confirm('ลบ?')) { await axios.post('http://localhost:3000/api/users/topics/delete', { id }); emit('update:topics'); } };
const deleteIndicator = async (id) => { if(confirm('ลบ?')) { await axios.post('http://localhost:3000/api/users/indicators/delete', { id }); emit('update:topics'); } };

const viewDetail = (user) => { selectedUser.value = user; };

// ==========================================
// ส่วนที่แก้ไข: เพิ่มลอจิก PDF จาก Code 2 มาใส่
// ==========================================

// ฟังก์ชันโหลดฟอนต์สารบัญ (ใช้ร่วมกัน)
const loadThaiFont = async (doc) => {
    const fontUrl = 'https://raw.githubusercontent.com/google/fonts/main/ofl/sarabun/Sarabun-Regular.ttf';
    const response = await fetch(fontUrl);
    const blob = await response.blob();
    return new Promise((resolve) => {
        const reader = new FileReader();
        reader.readAsDataURL(blob);
        reader.onloadend = function () {
            const base64data = reader.result.split(',')[1];
            doc.addFileToVFS('Sarabun-Regular.ttf', base64data);
            doc.addFont('Sarabun-Regular.ttf', 'Sarabun', 'normal');
            doc.setFont('Sarabun');
            resolve();
        };
    });
};

// 1. สร้าง PDF สำหรับผู้ใช้รายคน (ใน Modal)
const generateUserPDF = async (targetUser) => {
    try {
        const { jsPDF } = window.jspdf;
        const doc = new jsPDF();
        
        await loadThaiFont(doc); // โหลดฟอนต์

        // หัวกระดาษ
        doc.setFontSize(18);
        doc.text(`ผลการประเมิน: ${targetUser.name}`, 14, 20);
        doc.setFontSize(14);
        doc.text(`แผนก: ${targetUser.department}`, 14, 30);
        doc.text(`สถานะ: ${statusMap[targetUser.status] || targetUser.status}`, 14, 38);

        // เตรียมข้อมูลตารางคะแนน
        const tableColumn = ["หัวข้อ", "ตัวชี้วัด", "ประเมินตนเอง", "กรรมการ"];
        const tableRows = [];

        props.topics.forEach(topic => {
            // เพิ่มแถวหัวข้อ (เป็น Header ย่อย)
            tableRows.push([{ content: topic.name, colSpan: 4, styles: { fillColor: [240, 240, 240], fontStyle: 'bold' } }]);
            
            topic.indicators.forEach(ind => {
                const selfScore = targetUser.selfScore?.[ind.id] || '-';
                const evalScore = targetUser.evaluatorScore?.[ind.id] || '-';
                tableRows.push([
                    '', // เว้นว่างช่องหัวข้อ
                    ind.name, 
                    selfScore, 
                    evalScore
                ]);
            });
        });

        // สร้างตาราง
        doc.autoTable({
            head: [tableColumn],
            body: tableRows,
            startY: 45,
            styles: { font: 'Sarabun', fontStyle: 'normal' },
            theme: 'grid'
        });

        doc.save(`ผลการประเมิน_${targetUser.name}.pdf`);

    } catch (err) {
        console.error(err);
        Swal.fire('Error', 'ไม่สามารถสร้าง PDF ได้ (ตรวจสอบ Internet หรือ Font)', 'error');
    }
};

// 2. สร้าง PDF สรุปภาพรวม (ปุ่มใหญ่ด้านขวา)
const generatePDF = async () => {
    try {
        const { jsPDF } = window.jspdf;
        const doc = new jsPDF();
        
        await loadThaiFont(doc); // โหลดฟอนต์

        doc.setFontSize(18);
        doc.text("รายงานสรุปผลการประเมินบุคลากร", 14, 22);
        doc.setFontSize(11);
        doc.text(`ข้อมูล ณ วันที่: ${new Date().toLocaleDateString('th-TH')}`, 14, 30);

        const tableColumn = ["ชื่อ-สกุล", "แผนก", "บทบาท", "สถานะ"];
        const tableRows = [];

        props.users.forEach(user => {
            const userData = [
                user.name, 
                user.department, 
                roleMap[user.role] || user.role, 
                statusMap[user.status] || user.status
            ];
            tableRows.push(userData);
        });

        doc.autoTable({ 
            head: [tableColumn], 
            body: tableRows, 
            startY: 40, 
            styles: { font: 'Sarabun', fontStyle: 'normal' } 
        });

        doc.save("รายงานสรุปภาพรวม.pdf");

    } catch (err) {
        console.error(err);
        Swal.fire('Error', 'ไม่สามารถโหลดฟอนต์ภาษาไทยได้', 'error');
    }
};
</script>