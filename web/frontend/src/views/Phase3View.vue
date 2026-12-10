<template>
  <div>
    <h2 class="page-title">3주차: 조기 경보 리드타임 및 TreeSHAP 근본 원인 진단</h2>
    <p class="page-sub">실제 고장 발생 중앙값 31.0분 전에 경보를 울렸으며, 진공 변동성과 냉각 압력 이탈의 물리적 인과관계를 규명했습니다.</p>

    <div class="grid-2">
      <div class="card">
        <h3>TreeSHAP 알람 유발 핵심 원인 변수 Top 10</h3>
        <canvas ref="shapChartRef"></canvas>
      </div>
      <div class="card">
        <h3>물리적 연쇄 고장 전이 메커니즘 (Episode #206)</h3>
        <table class="data-table">
          <thead>
            <tr><th>단계</th><th>발생 시점</th><th>물리적 이상 현상</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><span class="tag tag-blue">1단계</span></td>
              <td>고장 약 40분 전</td>
              <td><code>FLOWCOOLPRESSURE_dev100</code>이 기준선 대비 -8.5까지 선행 급락하며 냉각 계통 이상 시작</td>
            </tr>
            <tr>
              <td><span class="tag tag-blue">2단계</span></td>
              <td>고장 약 34분 전</td>
              <td>냉각 효율 저하 직후 챔버 내 열적 불안정이 전이되며 <code>IONGAUGEPRESSURE_std20</code>이 0.75까지 급등</td>
            </tr>
            <tr>
              <td><span class="tag tag-green">3단계</span></td>
              <td><strong>고장 31.0분 전</strong></td>
              <td>평활화 위험 확률이 임계값(0.1943)을 돌파해 첫 조기 경보 발령, 설비 정지 전 대응 골든타임 확보</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <h3>Episode #206 시계열 조기 경보 및 핵심 센서 궤적 (Lead Time: 31.0분)</h3>
      <canvas ref="epChartRef" height="100"></canvas>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { Chart, registerables } from 'chart.js'
Chart.register(...registerables)

const props = defineProps(['data'])
const shapChartRef = ref(null)
const epChartRef = ref(null)
let shapChart = null
let epChart = null

const renderCharts = () => {
  if (shapChartRef.value) {
    if (shapChart) shapChart.destroy()
    shapChart = new Chart(shapChartRef.value, {
      type: 'bar',
      data: {
        labels: props.data.phase3.shap_top10.labels,
        datasets: [{
          label: 'Mean |SHAP Value| (고장 알람 기여도)',
          data: props.data.phase3.shap_top10.values,
          backgroundColor: '#14b8a6',
          borderRadius: 4
        }]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        plugins: { legend: { labels: { color: '#cbd5e1' } } },
        scales: {
          x: { ticks: { color: '#cbd5e1' }, grid: { color: '#334155' } },
          y: { ticks: { color: '#cbd5e1', font: { size: 11 } }, grid: { color: '#334155' } }
        }
      }
    })
  }

  const ep = props.data.phase3.episode_206
  if (epChartRef.value && ep.time && ep.time.length > 0) {
    if (epChart) epChart.destroy()
    epChart = new Chart(epChartRef.value, {
      type: 'line',
      data: {
        labels: ep.time,
        datasets: [
          { label: 'Smoothed Fault Prob', data: ep.smooth_prob, borderColor: '#f43f5e', yAxisID: 'y', pointRadius: 0, borderWidth: 2 },
          { label: 'IONGAUGEPRESSURE_std20 (Top #1 SHAP)', data: ep.ion_std20, borderColor: '#14b8a6', yAxisID: 'y', pointRadius: 0, borderWidth: 2 },
          { label: 'FLOWCOOLPRESSURE_dev100 (Top #2 SHAP)', data: ep.cool_p_dev100, borderColor: '#38bdf8', yAxisID: 'y1', pointRadius: 0, borderWidth: 1.5 }
        ]
      },
      options: {
        responsive: true,
        interaction: { mode: 'index', intersect: false },
        plugins: { legend: { labels: { color: '#cbd5e1' } } },
        scales: {
          x: { ticks: { color: '#94a3b8', maxTicksLimit: 10 }, grid: { color: '#334155' } },
          y: { type: 'linear', position: 'left', ticks: { color: '#cbd5e1' }, grid: { color: '#334155' }, title: { display: true, text: 'Prob / Ion Std20', color: '#94a3b8' } },
          y1: { type: 'linear', position: 'right', ticks: { color: '#38bdf8' }, grid: { drawOnChartArea: false }, title: { display: true, text: 'Coolant P Dev100', color: '#38bdf8' } }
        }
      }
    })
  }
}

onMounted(renderCharts)
watch(() => props.data, renderCharts, { deep: true })
</script>