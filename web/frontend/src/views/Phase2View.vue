<template>
  <div>
    <h2 class="page-title">2주차: 누수 차단 모델링 및 알람 임계값 최적화</h2>
    <p class="page-sub">미래 고장에 대한 일반화 성능을 확보하기 위해 Event-Split 분할과 연속 알람 필터링을 적용했습니다.</p>

    <div class="grid-4">
      <div class="card">
        <div class="kpi-label">Event-Split ROC-AUC</div>
        <div class="kpi-value">{{ data.overview.roc_auc }}</div>
        <div class="kpi-desc">누적 타이머 제거로 시간 암기 차단</div>
      </div>
      <div class="card">
        <div class="kpi-label">최적 알람 임계값 (Threshold)</div>
        <div class="kpi-value">{{ data.phase2.best_threshold }}</div>
        <div class="kpi-desc">검증 셋(Val) Max F1 기준 도출</div>
      </div>
      <div class="card">
        <div class="kpi-label">필터링 후 오탐(FP) 감소</div>
        <div class="kpi-value">-{{ data.overview.fp_reduced.toLocaleString() }}건</div>
        <div class="kpi-desc">오탐률 {{ data.phase2.fp_rate_before }}% → {{ data.phase2.fp_rate_after }}%</div>
      </div>
      <div class="card">
        <div class="kpi-label">미경험 고장 에피소드 탐지</div>
        <div class="kpi-value">{{ data.phase2.test_caught_episodes }} / {{ data.phase2.test_total_episodes }}건</div>
        <div class="kpi-desc">사전 탐지율 {{ data.overview.total_episode_recall }}% 유지</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="card">
        <h3>5-Step 이동평균 필터 적용 전후 오탐(FP) 비교</h3>
        <canvas ref="fpChartRef"></canvas>
      </div>
      <div class="card">
        <h3>실무 FDC 관점의 모델 고도화 전략</h3>
        <table class="data-table">
          <thead>
            <tr><th>구분</th><th>적용 내용</th><th>효과</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Event-Split 분할</strong></td>
              <td>전체 282개 에피소드 중 앞 70% 학습/검증, 뒤 30%(44건)를 완전 분리 평가</td>
              <td>동일 사건 내 데이터 섞임(Leakage) 원천 차단</td>
            </tr>
            <tr>
              <td><strong>임계값 튜닝</strong></td>
              <td>불균형 데이터 분포에 맞춰 기본값 0.5 대신 Val 셋 최적값 0.1943 적용</td>
              <td>전조 재현율(Recall) 0% → 57.9% 복원</td>
            </tr>
            <tr>
              <td><strong>연속 알람 필터</strong></td>
              <td>예측 확률에 5-Step 이동평균을 적용해 단발성 센서 노이즈 튐 제거</td>
              <td>에피소드 탐지율(93.2%) 손실 없이 오탐 5,404건 감축</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { Chart, registerables } from 'chart.js'
Chart.register(...registerables)

const props = defineProps(['data'])
const fpChartRef = ref(null)
let chartInstance = null

const renderChart = () => {
  if (!fpChartRef.value) return
  if (chartInstance) chartInstance.destroy()
  chartInstance = new Chart(fpChartRef.value, {
    type: 'bar',
    data: {
      labels: ['기본 임계값 적용 (필터 전)', '5-Step 노이즈 필터 적용 후'],
      datasets: [{
        label: '정상 구간 오탐 건수 (False Positives)',
        data: [props.data.phase2.fp_before_filter, props.data.phase2.fp_after_filter],
        backgroundColor: ['#f43f5e', '#0ea5e9'],
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      plugins: { legend: { labels: { color: '#cbd5e1' } } },
      scales: {
        x: { ticks: { color: '#cbd5e1' }, grid: { color: '#334155' } },
        y: { ticks: { color: '#cbd5e1' }, grid: { color: '#334155' }, beginAtZero: true }
      }
    }
  })
}

onMounted(renderChart)
watch(() => props.data, renderChart, { deep: true })
</script>