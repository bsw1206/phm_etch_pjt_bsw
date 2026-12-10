<template>
  <div class="app-shell">
    <header class="navbar">
      <div class="nav-brand">
        <span class="badge-tool">TOOL: 03_M02</span>
        <strong>Etch FDC Predictive Maintenance</strong>
      </div>
      <nav class="nav-links">
        <router-link to="/">메인 소개</router-link>
        <router-link to="/phase1">1주차: 데이터 정제</router-link>
        <router-link to="/phase2">2주차: 모델·알람 튜닝</router-link>
        <router-link to="/phase3">3주차: 리드타임·SHAP</router-link>
        <router-link to="/issues">트러블슈팅</router-link>
      </nav>
    </header>

    <main class="container">
      <div v-if="apiStatus" class="status-bar">{{ apiStatus }}</div>
      <router-view :data="dashboardData" />
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const apiStatus = ref('')
const dashboardData = ref({
  overview: {
    tool_id: '03_M02',
    equipment: 'Semiconductor Etch Equipment (PHM 2018)',
    roc_auc: 0.8791,
    total_episode_recall: 93.2,
    active_episode_recall: 100.0,
    median_lead_time_min: 31.0,
    fp_reduced: 5404
  },
  phase1: {
    raw_rows: 5063046,
    processed_rows: 1346650,
    raw_fault_logs: 360,
    clustered_episodes: 282,
    csv_size_gb: 1.76,
    parquet_size_mb: 97.8,
    sensor_interval_sec: 4,
    pre_fault_window_sec: 2000
  },
  phase2: {
    best_threshold: 0.1943,
    fp_before_filter: 48913,
    fp_after_filter: 43509,
    fp_rate_before: 11.35,
    fp_rate_after: 10.10,
    test_total_episodes: 44,
    test_caught_episodes: 41
  },
  phase3: {
    lead_times_min: [],
    shap_top10: {
      labels: ['IONGAUGEPRESSURE_std20', 'FLOWCOOLPRESSURE_dev100', 'FLOWCOOLFLOWRATE_dev100', 'FLOWCOOLFLOWRATE_std20', 'FLOWCOOLPRESSURE_std20'],
      values: [0.228, 0.098, 0.088, 0.038, 0.033]
    },
    episode_206: { first_alarm_time: 0, fault_time: 0, threshold: 0.1943, time: [], smooth_prob: [], ion_std20: [], cool_p_dev100: [] }
  }
})

onMounted(async () => {
  try {
    const res = await axios.get('http://127.0.0.1:8000/api/dashboard/')
    dashboardData.value = res.data
  } catch (e) {
    apiStatus.value = 'Django API 연결 대기 중 (기본 요약 데이터로 표시됩니다)'
  }
})
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, sans-serif; background: #0f172a; color: #e2e8f0; line-height: 1.6; }
.navbar { display: flex; justify-content: space-between; align-items: center; padding: 16px 32px; background: #1e293b; border-bottom: 1px solid #334155; position: sticky; top: 0; z-index: 10; }
.nav-brand { display: flex; align-items: center; gap: 10px; font-size: 1.1rem; color: #f8fafc; }
.badge-tool { background: #0284c7; color: #fff; font-size: 0.75rem; font-weight: 700; padding: 3px 8px; border-radius: 4px; }
.nav-links { display: flex; gap: 8px; flex-wrap: wrap; }
.nav-links a { color: #94a3b8; text-decoration: none; padding: 8px 14px; border-radius: 6px; font-size: 0.92rem; font-weight: 500; transition: 0.2s; }
.nav-links a:hover { background: #334155; color: #fff; }
.nav-links a.router-link-active { background: #0ea5e9; color: #0f172a; font-weight: 700; }
.container { max-width: 1120px; margin: 0 auto; padding: 32px 20px 60px; }
.status-bar { background: #334155; color: #fbbf24; padding: 8px 14px; border-radius: 6px; font-size: 0.85rem; margin-bottom: 20px; }
.page-title { font-size: 1.8rem; color: #f8fafc; margin-bottom: 8px; }
.page-sub { color: #94a3b8; margin-bottom: 28px; font-size: 1rem; }
.grid-4 { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-bottom: 24px; }
.grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(440px, 1fr)); gap: 20px; margin-bottom: 24px; }
.card { background: #1e293b; border: 1px solid #334155; border-radius: 12px; padding: 22px; margin-bottom: 20px; }
.card h3 { color: #38bdf8; margin-bottom: 12px; font-size: 1.12rem; }
.kpi-label { font-size: 0.85rem; color: #94a3b8; margin-bottom: 6px; }
.kpi-value { font-size: 1.9rem; font-weight: 800; color: #f8fafc; }
.kpi-desc { font-size: 0.82rem; color: #34d399; margin-top: 4px; }
.data-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 0.92rem; }
.data-table th, .data-table td { padding: 12px; border-bottom: 1px solid #334155; text-align: left; }
.data-table th { color: #94a3b8; font-weight: 600; background: #0f172a; }
.tag { display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 0.78rem; font-weight: 600; }
.tag-blue { background: rgba(14, 165, 233, 0.2); color: #38bdf8; }
.tag-green { background: rgba(16, 185, 129, 0.2); color: #34d399; }
.tag-red { background: rgba(244, 63, 94, 0.2); color: #fb7185; }
</style>