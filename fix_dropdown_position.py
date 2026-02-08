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
# FRONTEND: AdminDashboard.vue (Fix Modal Position & Style)
# ==========================================
admin_dashboard_vue = """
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
        
        <div class="mt-auto bg-gradient-to-br from-slate-100 to-white rounded-2xl p-5 border border-slate-200 text-center mt-10">
            <div class="text-indigo-500 mb-2 flex justify-center transform scale-125">
                 <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"></path></svg>
            </div>
            <h4 class="text-slate-800 font-bold text-sm">สถานะระบบปกติ</h4>
            <p class="text-slate-500 text-xs mt-1">พร้อมใช้งาน 100%</p>
        </div>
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

        <!-- Add User Modal (Fixed Position & Dropdown Style) -->
        <div v-if="showAddUser" class="fixed inset-0 bg-slate-900/50 backdrop-blur-sm z-50 flex items-start justify-center pt-20 p-4 fade-in overflow-y-auto">
            <div class="bg-white rounded-2xl shadow-2xl w-full max-w-lg overflow-hidden relative">
                <div class="bg-indigo-600 px-6 py-4 flex justify-between items-center text-white">
                    <h3 class="font-bold text-lg flex items-center"><svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z"></path></svg> เพิ่มผู้ใช้งาน</h3>
                    <button @click="showAddUser=false" class="text-white/80 hover:text-white"><svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg></button>
                </div>
                <div class="p-6">
                    <form @submit.prevent="add" class="space-y-4">
                        <div class="grid grid-cols-2 gap-4">
                            <div><label class="block text-xs font-bold text-slate-500 uppercase mb-1">ชื่อ-นามสกุล</label><input v-model="newUser.name" class="w-full border border-slate-200 rounded-lg p-2.5 focus:ring-2 focus:ring-indigo-500 outline-none" required></div>
                            <div><label class="block text-xs font-bold text-slate-500 uppercase mb-1">Username</label><input v-model="newUser.username" class="w-full border border-slate-200 rounded-lg p-2.5 focus:ring-2 focus:ring-indigo-500 outline-none" required></div>
                        </div>
                        
                        <!-- Styled Department Select -->
                        <div>
                            <label class="block text-xs font-bold text-slate-500 uppercase mb-1">แผนก</label>
                            <div class="relative">
                                <select v-model="newUser.department" class="w-full border border-slate-200 rounded-lg p-2.5 focus:ring-2 focus:ring-indigo-500 outline-none bg-white appearance-none" required>
                                    <option value="" disabled>เลือกแผนก</option>
                                    <option v-for="dept in departments" :key="dept" :value="dept">{{ dept }}</option>
                                </select>
                                <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-4 text-gray-500">
                                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path></svg>
                                </div>
                            </div>
                        </div>
                        
                        <div>
                            <label class="block text-xs font-bold text-slate-500 uppercase mb-1">บทบาท</label>
                            <div class="relative">
                                <select v-model="newUser.role" class="w-full border border-slate-200 rounded-lg p-2.5 focus:ring-2 focus:ring-indigo-500 outline-none bg-white appearance-none">
                                    <option value="user">ครูผู้รับการประเมิน</option>
                                    <option value="evaluator">กรรมการประเมิน</option>
                                    <option value="admin">ผู้ดูแลระบบ</option>
                                </select>
                                <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-4 text-gray-500">
                                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path></svg>
                                </div>
                            </div>
                        </div>
                        <div class="flex justify-end gap-3 pt-4 border-t border-slate-100 mt-4">
                            <button type="button" @click="showAddUser=false" class="px-5 py-2.5 text-slate-500 hover:bg-slate-100 rounded-lg font-medium transition">ยกเลิก</button>
                            <button class="bg-indigo-600 text-white px-6 py-2.5 rounded-lg hover:bg-indigo-700 font-bold shadow-md transition">บันทึกข้อมูล</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
        
        <!-- Detail Modal (With PDF Button) -->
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
                    <div class="flex items-center justify-between bg-slate-50 p-4 rounded-xl border border-slate-100">
                        <div>
                            <span class="text-xs font-bold text-slate-400 uppercase">สถานะปัจจุบัน</span>
                            <div class="flex items-center mt-1">
                                <span :class="`w-2.5 h-2.5 rounded-full mr-2 ${selectedUser.status==='completed'?'bg-green-500':selectedUser.status==='submitted'?'bg-yellow-500':'bg-slate-400'}`"></span>
                                <span class="font-bold text-slate-700">{{ statusMap[selectedUser.status] || selectedUser.status }}</span>
                            </div>
                        </div>
                    </div>

                    <div v-for="topic in topics" :key="topic.id" class="border border-slate-100 rounded-xl overflow-hidden">
                        <div class="bg-slate-50 px-4 py-2 font-bold text-slate-700 text-sm border-b border-slate-100">{{ topic.name }}</div>
                        <div class="divide-y divide-slate-100">
                            <div v-for="ind in topic.indicators" :key="ind.id" class="p-3 flex justify-between items-center text-sm hover:bg-slate-50 transition">
                                <span class="text-slate-600">{{ ind.name }}</span>
                                <div class="flex gap-3">
                                    <span class="bg-blue-50 text-blue-700 px-2 py-1 rounded text-xs font-medium border border-blue-100">ตนเอง: {{ selectedUser.selfScore?.[ind.id] || '-' }}</span>
                                    <span class="bg-green-50 text-green-700 px-2 py-1 rounded text-xs font-bold border border-green-100">กก.: {{ selectedUser.evaluatorScore?.[ind.id] || '-' }}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="p-4 border-t border-slate-100 flex justify-end bg-slate-50 rounded-b-2xl gap-3">
                    <button v-if="selectedUser.status === 'completed'" @click="generateUserPDF(selectedUser)" class="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 font-medium transition shadow-sm flex items-center">
                        <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                        ดาวน์โหลด PDF
                    </button>
                    <button @click="selectedUser=null" class="bg-white border border-slate-200 text-slate-600 px-4 py-2 rounded-lg hover:bg-slate-50 font-medium transition shadow-sm">ปิดหน้าต่าง</button>
                </div>
             </div>
        </div>

        <div class="flex flex-col xl:flex-row gap-8">
            <div class="flex-1 bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden flex flex-col">
                <div class="px-6 py-5 border-b border-slate-100 flex justify-between items-center bg-white">
                    <h3 class="font-bold text-slate-800 text-lg">รายชื่อบุคลากร</h3>
                    <span class="bg-slate-100 text-slate-600 text-xs px-2.5 py-1 rounded-full font-bold">{{ users.length }} คน</span>
                </div>
                <div class="overflow-x-auto">
                    <table class="min-w-full divide-y divide-slate-100">
                        <thead class="bg-slate-50/50"><tr>
                            <th class="px-6 py-4 text-left text-xs font-bold text-slate-500 uppercase tracking-wider">ชื่อ-สกุล</th>
                            <th class="px-6 py-4 text-left text-xs font-bold text-slate-500 uppercase tracking-wider">บทบาท</th>
                            <th class="px-6 py-4 text-left text-xs font-bold text-slate-500 uppercase tracking-wider">สถานะ</th>
                            <th class="px-6 py-4 text-right text-xs font-bold text-slate-500 uppercase tracking-wider">จัดการ</th>
                        </tr></thead>
                        <tbody class="divide-y divide-slate-50">
                            <tr v-for="u in users" :key="u.id" class="hover:bg-indigo-50/10 transition duration-150">
                                <td class="px-6 py-4 whitespace-nowrap">
                                    <div class="flex items-center">
                                        <div class="h-10 w-10 rounded-full bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-white font-bold text-sm shadow-md border-2 border-white">
                                            {{ u.name.charAt(0) }}
                                        </div>
                                        <div class="ml-4">
                                            <div class="text-sm font-bold text-slate-800">{{u.name}}</div>
                                            <div class="text-xs text-slate-500">{{u.department}}</div>
                                        </div>
                                    </div>
                                </td>
                                <td class="px-6 py-4 whitespace-nowrap"><span class="px-3 py-1 bg-slate-100 text-slate-600 rounded-full text-xs font-bold border border-slate-200">{{roleMap[u.role]}}</span></td>
                                <td class="px-6 py-4 whitespace-nowrap">
                                    <span v-if="u.role==='user'" :class="`inline-flex items-center px-3 py-1 rounded-full text-xs font-bold border ${u.status==='completed'?'bg-green-50 text-green-700 border-green-200':u.status==='submitted'?'bg-yellow-50 text-yellow-700 border-yellow-200':'bg-slate-50 text-slate-500 border-slate-200'}`">
                                        <span :class="`w-2 h-2 rounded-full mr-2 ${u.status==='completed'?'bg-green-500':u.status==='submitted'?'bg-yellow-500':'bg-slate-400'}`"></span>
                                        {{statusMap[u.status]||'-'}}
                                    </span>
                                    <span v-else class="text-slate-300">-</span>
                                </td>
                                <td class="px-6 py-4 whitespace-nowrap text-right flex justify-end gap-2 items-center">
                                    <button @click="viewDetail(u)" class="text-indigo-600 hover:text-indigo-900 bg-indigo-50 hover:bg-indigo-100 px-3 py-1.5 rounded-lg transition text-xs font-bold flex items-center">
                                        <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"></path></svg>
                                        ดูรายละเอียด
                                    </button>
                                    <button @click="del(u.id)" class="text-slate-400 hover:text-red-600 transition p-2 rounded-lg hover:bg-red-50" title="ลบข้อมูล"><svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg></button>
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
                    <div class="absolute top-0 right-0 -mt-4 -mr-4 w-32 h-32 bg-white opacity-10 rounded-full blur-2xl group-hover:scale-110 transition-transform duration-500"></div>
                    <h3 class="font-bold text-lg mb-2 relative z-10">สรุปผลภาพรวม</h3>
                    <p class="text-indigo-100 text-xs mb-6 relative z-10 leading-relaxed">ดาวน์โหลดรายงานสรุปสถานะบุคลากรทั้งหมดในรูปแบบ PDF เพื่อนำเสนอผู้บริหาร</p>
                    <button @click="generatePDF" class="w-full bg-white text-indigo-700 py-3 rounded-xl text-sm font-bold shadow-md hover:shadow-xl hover:bg-indigo-50 transition flex items-center justify-center gap-2 relative z-10">
                        <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20"><path d="M6 2a2 2 0 00-2 2v12a2 2 0 002 2h8a2 2 0 002-2V7.414A2 2 0 0015.414 6L12 2.586A2 2 0 0010.586 2H6zm5 6a1 1 0 10-2 0v3.586l-1.293-1.293a1 1 0 10-1.414 1.414l3 3a1 1 0 001.414 0l3-3a1 1 0 00-1.414-1.414L11 11.586V8z"></path></svg>
                        ดาวน์โหลด PDF รวม
                    </button>
                </div>
            </div>
        </div>
      </div>

      <!-- CRITERIA TAB (Beautiful Grid) -->
      <div v-if="activeTab === 'criteria'" class="max-w-6xl mx-auto space-y-8">
         <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
                <h2 class="text-3xl font-extrabold text-slate-800">จัดการเกณฑ์การประเมิน</h2>
                <p class="text-slate-500 mt-1">กำหนดหัวข้อหลักและตัวชี้วัดย่อยสำหรับการประเมิน</p>
            </div>
            <button @click="openAddTopic" class="bg-indigo-600 hover:bg-indigo-700 text-white px-6 py-3 rounded-xl shadow-lg shadow-indigo-200 transition font-bold flex items-center">
                <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path></svg>
                เพิ่มหัวข้อหลัก
            </button>
         </div>

         <div class="grid grid-cols-1 gap-8">
            <div v-for="(topic, index) in topics" :key="topic.id" class="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden group hover:shadow-xl transition-all duration-300">
                <div class="bg-slate-50/50 px-8 py-5 border-b border-slate-100 flex flex-col md:flex-row md:items-center justify-between gap-4">
                    <div class="flex items-center gap-4">
                        <span class="flex-shrink-0 w-10 h-10 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600 text-white font-bold text-lg flex items-center justify-center shadow-md">{{ index + 1 }}</span>
                        <h3 class="font-bold text-xl text-slate-800">{{ topic.name }}</h3>
                    </div>
                    <div class="flex items-center gap-3">
                        <button @click="openAddIndicator(topic.id)" class="px-4 py-2 bg-white border border-slate-200 text-slate-600 rounded-lg hover:border-indigo-300 hover:text-indigo-600 transition font-bold text-xs uppercase tracking-wide flex items-center">
                            + เพิ่มตัวชี้วัด
                        </button>
                        <button @click="deleteTopic(topic.id)" class="p-2 text-slate-400 hover:text-red-500 hover:bg-red-50 rounded-lg transition" title="ลบหัวข้อ">
                            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                        </button>
                    </div>
                </div>
                
                <div class="p-4">
                    <ul class="space-y-2">
                        <li v-for="(ind, i) in topic.indicators" :key="ind.id" class="p-4 hover:bg-slate-50 rounded-xl transition border border-transparent hover:border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                            <div class="flex-1">
                                <div class="flex items-center gap-3 mb-1">
                                    <span class="text-xs font-bold text-slate-400 bg-slate-100 px-2 py-0.5 rounded">ตัวชี้วัดที่ {{ index + 1 }}.{{ i + 1 }}</span>
                                    <h4 class="font-bold text-slate-700 text-base">{{ ind.name }}</h4>
                                </div>
                                <p class="text-sm text-slate-500 pl-2 leading-relaxed border-l-2 border-slate-200 ml-1">{{ ind.description }}</p>
                            </div>
                            <div class="flex items-center gap-5 sm:border-l sm:border-slate-100 sm:pl-5">
                                <div class="text-center min-w-[80px]">
                                    <span class="block text-[10px] text-slate-400 uppercase font-bold tracking-wider mb-1">น้ำหนัก</span>
                                    <span class="inline-block text-lg font-black text-indigo-600 bg-indigo-50 px-3 py-0.5 rounded-lg border border-indigo-100">{{ ind.weight }}%</span>
                                </div>
                                <button @click="deleteIndicator(ind.id)" class="text-slate-300 hover:text-red-500 p-2 rounded-full hover:bg-red-50 transition">
                                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
                                </button>
                            </div>
                        </li>
                    </ul>
                    <div v-if="!topic.indicators.length" class="text-center py-10 text-slate-400 text-sm bg-slate-50/50 rounded-xl border border-dashed border-slate-200 m-2">
                        ยังไม่มีตัวชี้วัดในหัวข้อนี้
                    </div>
                </div>
            </div>
         </div>
      </div>

      <!-- Settings Tab -->
      <div v-if="activeTab === 'settings'" class="max-w-4xl mx-auto py-6">
        <div class="bg-white rounded-3xl shadow-xl shadow-slate-200 border border-slate-100 overflow-hidden">
            <div class="bg-slate-900 px-10 py-12 text-white relative overflow-hidden">
                <div class="absolute top-0 right-0 w-64 h-64 bg-white opacity-5 rounded-full -mr-16 -mt-16"></div>
                <h2 class="text-3xl font-extrabold relative z-10">ตั้งค่าเวลาการประเมิน</h2>
                <p class="text-slate-400 mt-2 relative z-10 font-light">กำหนดช่วงเวลาเปิด-ปิดระบบ เพื่อควบคุมการเข้าถึงแบบฟอร์ม</p>
            </div>
            <div class="p-12">
                <div class="grid grid-cols-1 md:grid-cols-2 gap-12">
                    <div class="relative">
                        <label class="block text-sm font-bold text-slate-700 mb-2 uppercase tracking-wide">วันเริ่มต้น (Start Date)</label>
                        <input v-model="settings.start" type="datetime-local" class="w-full bg-slate-50 border-2 border-slate-200 rounded-xl px-4 py-3 focus:bg-white focus:border-indigo-500 focus:ring-0 outline-none transition font-medium text-slate-700">
                        <p class="mt-3 text-sm text-green-600 font-medium bg-green-50 px-3 py-1.5 rounded-lg inline-block border border-green-100 flex items-center">
                            <span class="w-2 h-2 bg-green-500 rounded-full mr-2"></span> {{formatDateThai(settings.start)}}
                        </p>
                    </div>
                    <div class="relative">
                        <label class="block text-sm font-bold text-slate-700 mb-2 uppercase tracking-wide">วันสิ้นสุด (End Date)</label>
                        <input v-model="settings.end" type="datetime-local" class="w-full bg-slate-50 border-2 border-slate-200 rounded-xl px-4 py-3 focus:bg-white focus:border-indigo-500 focus:ring-0 outline-none transition font-medium text-slate-700">
                        <p class="mt-3 text-sm text-red-600 font-medium bg-red-50 px-3 py-1.5 rounded-lg inline-block border border-red-100 flex items-center">
                            <span class="w-2 h-2 bg-red-500 rounded-full mr-2"></span> {{formatDateThai(settings.end)}}
                        </p>
                    </div>
                </div>
                <div class="mt-12 pt-8 border-t border-slate-100 flex justify-end">
                    <button @click="saveSettings" class="bg-indigo-600 text-white px-10 py-4 rounded-xl hover:bg-indigo-700 font-bold shadow-xl shadow-indigo-200 transition transform hover:-translate-y-1 flex items-center text-lg">
                        <svg class="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
                        บันทึกการเปลี่ยนแปลง
                    </button>
                </div>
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
const props = defineProps(['users', 'topics']);
const emit = defineEmits(['update:users', 'update:topics']);
const activeTab = ref('overview');
const showAddUser = ref(false);
const selectedUser = ref(null);
const newUser = ref({name:'', username:'', department:'', role:'user'});
const stats = ref({ total:0, pending:0, completed:0, avgScore:'0.00' });
const settings = ref({ start: '', end: '' });
const roleMap = { 'admin': 'ผู้ดูแล', 'user': 'ครู', 'evaluator': 'กรรมการ' };
const statusMap = { 'pending': 'ยังไม่ส่ง', 'submitted': 'รอตรวจ', 'completed': 'เสร็จสมบูรณ์' };
const statsDisplay = computed(() => [
    { label: 'ทั้งหมด', value: stats.value.total, bgIcon:'bg-blue-100 text-blue-600', textIcon:'text-blue-600' }, 
    { label: 'รอตรวจ', value: stats.value.pending, bgIcon:'bg-yellow-100 text-yellow-600', textIcon:'text-yellow-600' }, 
    { label: 'เสร็จสิ้น', value: stats.value.completed, bgIcon:'bg-green-100 text-green-600', textIcon:'text-green-600' }, 
    { label: 'คะแนนเฉลี่ย', value: stats.value.avgScore, bgIcon:'bg-indigo-100 text-indigo-600', textIcon:'text-indigo-600' }
]);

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

const formatDateThai = (d) => d ? new Date(d).toLocaleString('th-TH') : '-';
const fetchStats = async () => { try { const res = await axios.get('http://localhost:3000/api/users/stats'); stats.value = res.data; } catch(e){} };
onMounted(async () => { fetchStats(); try { const res = await axios.get('http://localhost:3000/api/users/settings'); if(res.data) settings.value = { start: res.data.evaluation_start, end: res.data.evaluation_end }; } catch(e){} });

const add = async () => { try { await axios.post('http://localhost:3000/api/users/create', newUser.value); Swal.fire('Saved','','success'); showAddUser.value=false; emit('update:users'); fetchStats(); } catch(e){} };
const del = async (id) => { if(confirm('Delete?')) { await axios.post('http://localhost:3000/api/users/delete', { userId: id }); emit('update:users'); fetchStats(); } };
const saveSettings = async () => { try { await axios.post('http://localhost:3000/api/users/settings', settings.value); Swal.fire('Saved','','success'); } catch(e){} };

// Topic Management
const openAddTopic = async () => {
    const { value: name } = await Swal.fire({ input: 'text', title: 'ชื่อหัวข้อหลัก', showCancelButton: true });
    if (name) {
        await axios.post('http://localhost:3000/api/users/topics', { name });
        emit('update:topics'); // Refresh Topics
    }
};

const openAddIndicator = async (topicId) => {
    const { value: formValues } = await Swal.fire({
        title: 'เพิ่มตัวชี้วัด',
        html: '<input id="swal-input1" class="swal2-input" placeholder="ชื่อตัวชี้วัด">' +
              '<input id="swal-input2" class="swal2-input" placeholder="คำอธิบาย">' +
              '<input id="swal-input3" type="number" class="swal2-input" placeholder="น้ำหนักคะแนน">',
        focusConfirm: false,
        preConfirm: () => {
            return [
                document.getElementById('swal-input1').value,
                document.getElementById('swal-input2').value,
                document.getElementById('swal-input3').value
            ]
        }
    });

    if (formValues) {
        await axios.post('http://localhost:3000/api/users/indicators', { topicId, name: formValues[0], description: formValues[1], weight: formValues[2] });
        emit('update:topics');
    }
};

const deleteTopic = async (id) => { if(confirm('ลบหัวข้อนี้?')) { await axios.post('http://localhost:3000/api/users/topics/delete', { id }); emit('update:topics'); } };
const deleteIndicator = async (id) => { if(confirm('ลบตัวชี้วัด?')) { await axios.post('http://localhost:3000/api/users/indicators/delete', { id }); emit('update:topics'); } };

const viewDetail = (user) => { selectedUser.value = user; };

const generateUserPDF = async (targetUser) => {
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

            // Header
            doc.setFontSize(22);
            doc.text("ผลการประเมินบุคลากร (รายบุคคล)", 105, 20, null, null, "center");
            
            // Info
            doc.setFontSize(12);
            doc.text(`ชื่อ-สกุล: ${targetUser.name}`, 15, 35);
            doc.text(`แผนกวิชา: ${targetUser.department}`, 15, 42);
            doc.text(`วันที่ออกรายงาน: ${new Date().toLocaleString('th-TH')}`, 15, 49);

            // Table Data
            let totalScore = 0;
            let maxScore = 0;
            const tableRows = [];

            props.topics.forEach(topic => {
                topic.indicators.forEach(ind => {
                    const score = targetUser.evaluatorScore?.[ind.id] || 0;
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
                headStyles: { fillColor: [79, 70, 229], fontStyle: 'normal' } // Force normal font
            });

            // Summary
            const finalY = doc.lastAutoTable.finalY + 15;
            const percent = maxScore > 0 ? (totalScore / maxScore) * 100 : 0;
            const resultText = percent >= 60 ? "ผ่านการประเมิน" : "ไม่ผ่านการประเมิน";

            // Color logic
            if (percent >= 60) doc.setTextColor(0, 128, 0); // Green
            else doc.setTextColor(255, 0, 0); // Red

            doc.setFontSize(14);
            doc.text(`คะแนนรวม: ${totalScore} / ${maxScore} (${percent.toFixed(2)}%)`, 15, finalY);
            doc.text(`ผลสรุป: ${resultText}`, 15, finalY + 8);

            doc.save(`Report_${targetUser.name}.pdf`);
        };
    } catch (e) { alert("Error generating PDF"); }
};

const generatePDF = async () => {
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
          const base64data = reader.result.split(',')[1];
          doc.addFileToVFS('Sarabun-Regular.ttf', base64data);
          doc.addFont('Sarabun-Regular.ttf', fontName, 'normal');
          doc.setFont(fontName);
          doc.setFontSize(18);
          doc.text("รายงานสรุปผลการประเมินบุคลากร (ภาพรวม)", 14, 22);
          doc.setFontSize(11);
          doc.text(`วันที่ออกรายงาน: ${new Date().toLocaleString('th-TH')}`, 14, 30);
          
          // Stats Summary in PDF
          doc.text(`บุคลากรทั้งหมด: ${stats.value.total} คน`, 14, 40);
          doc.text(`ประเมินเสร็จสิ้น: ${stats.value.completed} คน`, 80, 40);
          doc.text(`คะแนนเฉลี่ยรวม: ${stats.value.avgScore}`, 150, 40);

          const tableColumn = ["ชื่อ-สกุล", "แผนก", "บทบาท", "สถานะ"];
          const tableRows = [];
          props.users.forEach(user => {
            const userData = [user.name, user.department, roleMap[user.role] || user.role, statusMap[user.status] || user.status];
            tableRows.push(userData);
          });
          
          doc.autoTable({ 
            head: [tableColumn], 
            body: tableRows, 
            startY: 50, 
            styles: { font: fontName, fontStyle: 'normal' },
            headStyles: { fillColor: [79, 70, 229] } // Indigo Header
          });
          doc.save("รายงานสรุปภาพรวม.pdf");
      };
  } catch (err) { alert("ไม่สามารถโหลดฟอนต์ภาษาไทยได้"); }
};
</script>
"""

create_file(os.path.join(FRONTEND_SRC, "components", "AdminDashboard.vue"), admin_dashboard_vue)
print("✅ Fixed Admin PDF Only (Added View Detail Button & Modal)!")