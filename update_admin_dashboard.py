import os

FILE_PATH = os.path.join("frontend", "src", "components", "AdminDashboard.vue")

# UI เดิมที่สวยงาม + Logic PDF หน้าบ้านที่แก้ Error แล้ว
admin_dashboard_content = """<template>
  <div class="flex h-[calc(100vh-4rem)] bg-gray-50 font-sarabun">
    
    <!-- Sidebar เมนูซ้าย (UI เดิม) -->
    <aside class="w-64 bg-white shadow-lg border-r border-gray-100 hidden md:flex flex-col z-10">
      <div class="p-6">
        <h3 class="text-xs uppercase text-gray-400 font-bold tracking-wider mb-6">เมนูหลัก</h3>
        <nav class="space-y-3">
          <button
            @click="activeTab = 'overview'"
            :class="`w-full text-left flex items-center px-4 py-3 rounded-xl transition-all duration-200 group ${activeTab === 'overview' ? 'bg-indigo-50 text-indigo-700 shadow-sm' : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'}`"
          >
            <div :class="`p-2 rounded-lg mr-3 ${activeTab === 'overview' ? 'bg-indigo-100' : 'bg-gray-100 group-hover:bg-gray-200'}`">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V2z"></path></svg>
            </div>
            <span class="font-medium">ภาพรวมระบบ</span>
          </button>
          
          <button
            @click="activeTab = 'settings'"
            :class="`w-full text-left flex items-center px-4 py-3 rounded-xl transition-all duration-200 group ${activeTab === 'settings' ? 'bg-indigo-50 text-indigo-700 shadow-sm' : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'}`"
          >
            <div :class="`p-2 rounded-lg mr-3 ${activeTab === 'settings' ? 'bg-indigo-100' : 'bg-gray-100 group-hover:bg-gray-200'}`">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"></path></svg>
            </div>
            <span class="font-medium">ตั้งค่าช่วงเวลา</span>
          </button>
        </nav>
      </div>
    </aside>

    <!-- Content Area -->
    <main class="flex-1 overflow-y-auto p-4 md:p-8 fade-in">

      <!-- TAB: OVERVIEW -->
      <div v-if="activeTab === 'overview'" class="space-y-8">
        
        <!-- Header -->
        <div class="flex flex-col sm:flex-row justify-between items-center gap-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
            <div>
                <h2 class="text-2xl font-bold text-gray-800">แดชบอร์ดผู้ดูแลระบบ</h2>
                <p class="text-gray-500 text-sm mt-1">จัดการข้อมูลบุคลากรและติดตามสถานะการประเมิน</p>
            </div>
            <button @click="showAddUser = !showAddUser" class="bg-indigo-600 text-white px-6 py-3 rounded-xl shadow-lg shadow-indigo-200 hover:bg-indigo-700 hover:shadow-indigo-300 flex items-center transition-all transform hover:-translate-y-0.5 font-medium">
                <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path></svg>
                เพิ่มผู้ใช้งาน
            </button>
        </div>

        <!-- Stats Cards -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div v-for="(stat, index) in statsDisplay" :key="index" :class="`bg-white p-6 rounded-2xl shadow-sm border border-gray-100 relative overflow-hidden group hover:shadow-md transition-all`">
            <div :class="`absolute right-0 top-0 w-24 h-24 -mr-8 -mt-8 rounded-full opacity-10 ${stat.bg}`"></div>
            <div class="relative z-10">
                <h3 class="text-gray-500 text-sm font-medium mb-1">{{ stat.label }}</h3>
                <p :class="`text-4xl font-bold tracking-tight ${stat.text}`">{{ stat.value }}</p>
            </div>
          </div>
        </div>

        <!-- Add User Modal -->
        <div v-if="showAddUser" class="bg-white p-8 rounded-2xl shadow-xl border border-indigo-100 fade-in relative mb-8">
            <button @click="showAddUser = false" class="absolute top-4 right-4 text-gray-400 hover:text-gray-600"><svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg></button>
            <h3 class="text-xl font-bold mb-6 text-gray-800 flex items-center">
                <span class="bg-indigo-100 p-2 rounded-lg mr-3 text-indigo-600"><svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z"></path></svg></span>
                เพิ่มข้อมูลผู้ใช้งานใหม่
            </h3>
            <form @submit.prevent="add" class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div><label class="block text-sm font-medium text-gray-700 mb-2">ชื่อ-นามสกุล</label><input v-model="newUser.name" class="w-full bg-gray-50 border border-gray-200 p-3 rounded-xl focus:bg-white focus:ring-2 focus:ring-indigo-500 outline-none transition" required placeholder="นายรักเรียน เพียรศึกษา"></div>
                <div><label class="block text-sm font-medium text-gray-700 mb-2">ชื่อผู้ใช้งาน</label><input v-model="newUser.username" class="w-full bg-gray-50 border border-gray-200 p-3 rounded-xl focus:bg-white focus:ring-2 focus:ring-indigo-500 outline-none transition" required placeholder="teacher01"></div>
                <div><label class="block text-sm font-medium text-gray-700 mb-2">แผนก</label><input v-model="newUser.department" class="w-full bg-gray-50 border border-gray-200 p-3 rounded-xl focus:bg-white focus:ring-2 focus:ring-indigo-500 outline-none transition" required placeholder="เทคโนโลยีสารสนเทศ"></div>
                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-2">บทบาท</label>
                    <select v-model="newUser.role" class="w-full bg-gray-50 border border-gray-200 p-3 rounded-xl appearance-none focus:bg-white focus:ring-2 focus:ring-indigo-500 outline-none transition">
                        <option value="user">ครูผู้รับการประเมิน</option>
                        <option value="evaluator">กรรมการประเมิน</option>
                        <option value="admin">ผู้ดูแลระบบ</option>
                    </select>
                </div>
                <div class="md:col-span-2 flex justify-end gap-3 mt-4">
                    <button type="button" @click="showAddUser=false" class="px-6 py-2.5 text-gray-500 hover:bg-gray-100 rounded-xl font-medium transition">ยกเลิก</button>
                    <button class="bg-indigo-600 text-white px-8 py-2.5 rounded-xl hover:bg-indigo-700 font-bold shadow-md shadow-indigo-200 transition">บันทึกข้อมูล</button>
                </div>
            </form>
        </div>

        <!-- Table & Side Panel Grid -->
        <div class="grid grid-cols-1 xl:grid-cols-4 gap-8">
            
            <!-- Users List Table -->
            <div class="xl:col-span-3 bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden flex flex-col">
                <div class="px-6 py-5 border-b border-gray-100 bg-white flex justify-between items-center">
                    <h3 class="font-bold text-gray-800 text-lg">รายชื่อบุคลากร</h3>
                </div>
                <div class="overflow-x-auto">
                    <table class="min-w-full divide-y divide-gray-100">
                        <thead class="bg-gray-50">
                            <tr>
                                <th class="px-6 py-4 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">ชื่อ-สกุล</th>
                                <th class="px-6 py-4 text-center text-xs font-bold text-gray-500 uppercase tracking-wider">สถานะการเปิดรับ</th>
                                <th class="px-6 py-4 text-center text-xs font-bold text-gray-500 uppercase tracking-wider">หลักฐาน</th>
                                <th class="px-6 py-4 text-right text-xs font-bold text-gray-500 uppercase tracking-wider">จัดการ</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-gray-50">
                            <tr v-for="u in users" :key="u.id" class="hover:bg-indigo-50/30 transition duration-150">
                                <td class="px-6 py-4">
                                    <div class="flex items-center">
                                        <div class="h-9 w-9 rounded-full bg-gradient-to-br from-indigo-500 to-purple-500 flex items-center justify-center text-white font-bold text-sm mr-3 shadow-sm">{{ u.name.charAt(0) }}</div>
                                        <div><div class="text-sm font-bold text-gray-800">{{u.name}}</div><div class="text-xs text-gray-500">{{u.department}}</div></div>
                                    </div>
                                </td>
                                
                                <!-- Toggle Switch -->
                                <td class="px-6 py-4 text-center">
                                    <button @click="toggleEvaluation(u)" 
                                        :class="`relative inline-flex h-6 w-11 flex-shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors duration-200 ease-in-out focus:outline-none ${u.isEvaluationOpen ? 'bg-green-500' : 'bg-gray-300'}`">
                                        <span class="sr-only">Use setting</span>
                                        <span aria-hidden="true" :class="`pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow ring-0 transition duration-200 ease-in-out ${u.isEvaluationOpen ? 'translate-x-5' : 'translate-x-0'}`"></span>
                                    </button>
                                </td>

                                <!-- Evidence Count -->
                                <td class="px-6 py-4 text-center">
                                    <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${Object.keys(u.evidence || {}).length > 0 ? 'bg-blue-100 text-blue-800' : 'bg-gray-100 text-gray-500'}`">
                                        {{ Object.keys(u.evidence || {}).length }} ไฟล์
                                    </span>
                                </td>

                                <!-- Action Button -->
                                <td class="px-6 py-4 text-right">
                                    <button @click="openUserDetail(u)" class="text-indigo-600 hover:text-indigo-900 text-sm font-bold flex items-center justify-end gap-1 group">
                                        <svg class="w-4 h-4 group-hover:scale-110 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"></path></svg>
                                        ตรวจสอบ
                                    </button>
                                    <button @click="del(u.id)" class="text-gray-400 hover:text-red-500 ml-3 transition"><svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg></button>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Side Panel (Report & Topics) -->
            <div class="xl:col-span-1 space-y-6">
                <!-- Report Card (เรียกฟังก์ชัน generatePDF หน้าบ้าน) -->
                <div class="bg-gradient-to-br from-indigo-600 to-violet-700 rounded-2xl shadow-xl p-6 text-white relative overflow-hidden">
                    <div class="absolute top-0 right-0 -mt-4 -mr-4 w-24 h-24 bg-white opacity-10 rounded-full blur-xl"></div>
                    <h3 class="font-bold text-lg mb-2 relative z-10">สรุปผลการประเมิน</h3>
                    <p class="text-indigo-100 text-sm mb-6 relative z-10 opacity-90">ดาวน์โหลดรายงานสรุปผลการประเมินทั้งหมดในรูปแบบ PDF</p>
                    <button @click="generatePDF" class="w-full bg-white text-indigo-700 py-3 rounded-xl text-sm font-bold shadow-sm hover:bg-indigo-50 transition flex items-center justify-center gap-2 relative z-10">
                        <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path d="M6 2a2 2 0 00-2 2v12a2 2 0 002 2h8a2 2 0 002-2V7.414A2 2 0 0015.414 6L12 2.586A2 2 0 0010.586 2H6zm5 6a1 1 0 10-2 0v3.586l-1.293-1.293a1 1 0 10-1.414 1.414l3 3a1 1 0 001.414 0l3-3a1 1 0 00-1.414-1.414L11 11.586V8z"></path></svg>
                        ดาวน์โหลด PDF
                    </button>
                </div>
                
                <!-- Topics List -->
                <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
                     <h3 class="font-bold text-gray-800 mb-4 text-sm uppercase tracking-wide">เกณฑ์การประเมิน</h3>
                     <div class="space-y-3">
                        <div v-for="topic in topics" :key="topic.id" class="p-3 bg-gray-50 rounded-xl border border-gray-100">
                             <div class="font-bold text-indigo-900 text-xs mb-2">{{ topic.name }}</div>
                             <div class="flex flex-wrap gap-2">
                                <span v-for="ind in topic.indicators" :key="ind.id" class="px-2 py-1 bg-white rounded-md border border-gray-200 text-[10px] text-gray-600 shadow-sm flex items-center">
                                    {{ ind.name }} <span class="ml-1 text-indigo-500 font-bold">({{ ind.weight }}%)</span>
                                </span>
                             </div>
                        </div>
                     </div>
                </div>
            </div>
        </div>
      </div>

      <!-- TAB: SETTINGS (UI เดิม) -->
      <div v-if="activeTab === 'settings'" class="max-w-4xl mx-auto py-6">
        <div class="bg-white rounded-2xl shadow-xl shadow-indigo-100/50 border border-indigo-50 overflow-hidden">
            <div class="bg-gradient-to-r from-indigo-600 to-indigo-800 px-8 py-10 text-white relative overflow-hidden">
                <div class="absolute top-0 right-0 w-64 h-64 bg-white opacity-5 rounded-full -mr-16 -mt-16"></div>
                <h2 class="text-3xl font-bold relative z-10 flex items-center">
                    <svg class="w-8 h-8 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                    ตั้งค่าช่วงเวลาการประเมิน
                </h2>
            </div>
            
            <div class="p-8">
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div class="bg-green-50 p-6 rounded-2xl border border-green-100">
                        <label class="block text-sm font-bold text-green-800 mb-3">วันเริ่มต้น (Start Date)</label>
                        <input v-model="settings.start" type="datetime-local" class="w-full bg-white border border-green-200 rounded-xl px-4 py-3 focus:ring-4 focus:ring-green-100 focus:border-green-400 outline-none transition text-gray-700 shadow-sm">
                    </div>
                    <div class="bg-red-50 p-6 rounded-2xl border border-red-100">
                        <label class="block text-sm font-bold text-red-800 mb-3">วันสิ้นสุด (End Date)</label>
                        <input v-model="settings.end" type="datetime-local" class="w-full bg-white border border-red-200 rounded-xl px-4 py-3 focus:ring-4 focus:ring-red-100 focus:border-red-400 outline-none transition text-gray-700 shadow-sm">
                    </div>
                </div>
                <div class="mt-10 pt-6 border-t border-gray-100 flex justify-end">
                    <button @click="saveSettings" class="bg-gray-900 hover:bg-black text-white px-8 py-3.5 rounded-xl transition-all shadow-lg hover:shadow-xl font-bold flex items-center transform hover:-translate-y-0.5">
                        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
                        บันทึกการเปลี่ยนแปลง
                    </button>
                </div>
            </div>
        </div>
      </div>
      
      <!-- USER DETAIL MODAL (UI เดิมที่เพิ่มกลับมา) -->
      <div v-if="selectedUser" class="fixed inset-0 z-50 overflow-y-auto" aria-labelledby="modal-title" role="dialog" aria-modal="true">
        <div class="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0">
          <div class="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity" @click="selectedUser = null" aria-hidden="true"></div>
          <span class="hidden sm:inline-block sm:align-middle sm:h-screen" aria-hidden="true">&#8203;</span>
          <div class="inline-block align-bottom bg-white rounded-2xl text-left overflow-hidden shadow-2xl transform transition-all sm:my-8 sm:align-middle sm:max-w-4xl sm:w-full">
            <div class="bg-white px-4 pt-5 pb-4 sm:p-6 sm:pb-4">
              <div class="flex justify-between items-center mb-6 border-b border-gray-100 pb-4">
                  <h3 class="text-xl leading-6 font-bold text-gray-900">รายละเอียด: <span class="text-indigo-600">{{ selectedUser.name }}</span></h3>
                  <button @click="$emit('download-user-pdf', selectedUser.id)" class="bg-indigo-50 text-indigo-700 hover:bg-indigo-100 px-4 py-2 rounded-lg font-bold text-sm transition flex items-center gap-2">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                    PDF
                  </button>
              </div>
              <div class="max-h-[60vh] overflow-y-auto pr-2">
                <div v-for="(topic, idx) in topics" :key="topic.id" class="mb-6">
                    <h4 class="text-md font-bold text-indigo-800 mb-3 bg-indigo-50/50 p-2 rounded-lg">{{ idx + 1 }}. {{ topic.name }}</h4>
                    <div class="space-y-3">
                        <div v-for="ind in topic.indicators" :key="ind.id" class="bg-gray-50 p-4 rounded-xl border border-gray-100 flex justify-between items-start">
                            <div class="flex-1 pr-4">
                                <p class="text-sm font-bold text-gray-900 mb-1">{{ ind.name }}</p>
                                <p class="text-xs text-gray-500">{{ ind.description }}</p>
                            </div>
                            <div class="flex flex-col items-end gap-2">
                                <div class="text-xs font-bold text-gray-400">คะแนน: <span class="text-indigo-600 text-lg">{{ selectedUser.selfScore?.[ind.id] || '-' }}</span>/5</div>
                                <a v-if="selectedUser.evidence?.[ind.id]" :href="`http://localhost:3000${selectedUser.evidence[ind.id]}`" target="_blank" class="inline-flex items-center px-3 py-1.5 text-xs font-bold rounded-lg text-white bg-indigo-500 hover:bg-indigo-600 transition">
                                    ดูไฟล์แนบ
                                </a>
                                <span v-else class="text-xs text-gray-400 bg-gray-100 px-2 py-1 rounded">ไม่มีไฟล์</span>
                            </div>
                        </div>
                    </div>
                </div>
              </div>
            </div>
            <div class="bg-gray-50 px-4 py-3 sm:px-6 sm:flex sm:flex-row-reverse">
              <button type="button" @click="selectedUser = null" class="w-full inline-flex justify-center rounded-xl border border-gray-300 shadow-sm px-4 py-2 bg-white text-base font-medium text-gray-700 hover:bg-gray-50 sm:ml-3 sm:w-auto sm:text-sm">ปิด</button>
            </div>
          </div>
        </div>
      </div>

    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue';
import Swal from 'sweetalert2';
import axios from 'axios';
import jsPDF from 'jspdf';
import 'jspdf-autotable'; // ต้อง import เพื่อใช้ autoTable

const props = defineProps(['users', 'topics']);
const emit = defineEmits(['update:users', 'download-user-pdf']); // ลบ download-overview ออกเพราะทำหน้าบ้านแล้ว

const activeTab = ref('overview');
const showAddUser = ref(false);
const selectedUser = ref(null);
const newUser = ref({name:'', username:'', department:'', role:'user'});
const stats = ref({ total:0, pending:0, completed:0, avgScore:'0.00' });
const settings = ref({ start: '', end: '' });

// Mappings
const roleMap = { 'admin': 'ผู้ดูแลระบบ', 'user': 'ครูผู้รับการประเมิน', 'evaluator': 'กรรมการประเมิน' };
const statusMap = { 'pending': 'ยังไม่ส่ง', 'submitted': 'รอตรวจ', 'completed': 'เสร็จสมบูรณ์' };

const statsDisplay = computed(() => [
  { label: 'บุคลากรทั้งหมด', value: stats.value.total, bg: 'bg-blue-500', text: 'text-blue-600' },
  { label: 'รอการประเมิน', value: stats.value.pending, bg: 'bg-yellow-500', text: 'text-yellow-600' },
  { label: 'ประเมินเสร็จสิ้น', value: stats.value.completed, bg: 'bg-green-500', text: 'text-green-600' },
  { label: 'คะแนนเฉลี่ยรวม', value: stats.value.avgScore, bg: 'bg-indigo-500', text: 'text-indigo-600' }
]);

const fetchStats = async () => {
    try {
        const res = await axios.get('http://localhost:3000/api/users/stats');
        stats.value = res.data;
    } catch(e) { console.error(e); }
};

onMounted(async () => {
    fetchStats();
    try {
        const res = await axios.get('http://localhost:3000/api/users/settings');
        if(res.data.evaluation_start) settings.value.start = res.data.evaluation_start;
        if(res.data.evaluation_end) settings.value.end = res.data.evaluation_end;
    } catch(err) { console.error(err); }
});

watch(() => props.users, () => { fetchStats(); }, { deep: true });

const add = async () => {
  try {
      await axios.post('http://localhost:3000/api/users/create', newUser.value);
      Swal.fire('สำเร็จ','เพิ่มผู้ใช้งานแล้ว','success');
      showAddUser.value=false;
      newUser.value = {name:'', username:'', department:'', role:'user'};
      emit('update:users'); 
  } catch(e) { Swal.fire('Error', '', 'error'); }
};

const del = async (id) => {
  if(confirm('ยืนยันการลบ?')) {
      await axios.post('http://localhost:3000/api/users/delete', { userId: id });
      emit('update:users');
  }
};

const saveSettings = async () => {
    try {
        await axios.post('http://localhost:3000/api/users/settings', settings.value);
        Swal.fire('สำเร็จ', 'บันทึกตั้งค่าแล้ว', 'success');
    } catch(err) { Swal.fire('Error', '', 'error'); }
};

const openUserDetail = (user) => { selectedUser.value = user; };
const toggleEvaluation = (user) => { user.isEvaluationOpen = !user.isEvaluationOpen; };

// ฟังก์ชันสร้าง PDF (Client-side) ที่แก้ Error แล้ว
const generatePDF = async () => {
    const doc = new jsPDF();
    const fontUrl = 'https://raw.githubusercontent.com/google/fonts/main/ofl/sarabun/Sarabun-Regular.ttf';
    const fontName = 'Sarabun';

    try {
      // โหลดฟอนต์ (อาจติด CORS หาก Server ปลายทางไม่อนุญาต แต่ Google Fonts Github มักจะได้)
      // *แนะนำ: ควรโหลดไฟล์ .ttf ไว้ในโปรเจกต์ (public/fonts) แล้ว fetch จาก local แทนจะเสถียรกว่า
      const response = await fetch(fontUrl);
      if (!response.ok) throw new Error('Network response was not ok');
      const blob = await response.blob();
      
      const reader = new FileReader();
      reader.readAsDataURL(blob);
      reader.onloadend = function () {
          const base64data = reader.result.split(',')[1];
          doc.addFileToVFS('Sarabun-Regular.ttf', base64data);
          doc.addFont('Sarabun-Regular.ttf', fontName, 'normal');
          doc.setFont(fontName);
          
          doc.setFontSize(18);
          doc.text("รายงาน: ระบบประเมินบุคลากร", 14, 22);
          doc.setFontSize(11);
          doc.text(`วันที่ออกรายงาน: ${new Date().toLocaleDateString('th-TH')}`, 14, 30);
          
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
              styles: { font: fontName, fontStyle: 'normal' },
              headStyles: { fillColor: [79, 70, 229] } // สี Indigo สวยๆ
          });
          doc.save("รายงานสรุปผลการประเมิน.pdf");
      };
  } catch (err) {
      console.error(err);
      Swal.fire('เกิดข้อผิดพลาด', 'ไม่สามารถโหลดฟอนต์ภาษาไทยได้ หรือติดปัญหา CORS', 'error');
  }
};

</script>
<style scoped>
.fade-in { animation: fadeIn 0.4s ease-out; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
</style>
"""

def create_admin_dashboard():
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        f.write(admin_dashboard_content)
    print(f"✅ Successfully updated: {FILE_PATH}")

if __name__ == "__main__":
    create_admin_dashboard()