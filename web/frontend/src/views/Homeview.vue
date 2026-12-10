<template>
  <div>
    <section class="hero">
      <span class="tag tag-blue">SEMICONDUCTOR ETCH FDC PORTFOLIO</span>
      <h1>반도체 식각 설비(03_M02) 고장 예지 및 근본 원인 진단 시스템</h1>
      <p>
        PHM 2018 Etch 설비의 4초 주기 센서 로그(압력·유량·챔버 진공도)를 기반으로 데이터 누수를 차단한 시계열 모델을 구축하고,
        실제 설비 정지 중앙값 31분 전 조기 경보와 TreeSHAP 기반 물리적 고장 전조 규명까지 구현한 End-to-End FDC 프로젝트입니다.
      </p>
      <div class="hero-actions">
        <router-link to="/phase3" class="btn-primary">리드타임 & SHAP 진단 결과 보기 →</router-link>
        <router-link to="/issues" class="btn-secondary">트러블슈팅 과정 보기</router-link>
      </div>
    </section>

    <div class="grid-4">
      <div class="card">
        <div class="kpi-label">미경험 고장 판별력 (ROC-AUC)</div>
        <div class="kpi-value">{{ data.overview.roc_auc }}</div>
        <div class="kpi-desc">누적 타이머 누수 제거 후 일반화 성능</div>
      </div>
      <div class="card">
        <div class="kpi-label">공정 가동 중 고장 탐지율</div>
        <div class="kpi-value">{{ data.overview.active_episode_recall }}%</div>
        <div class="kpi-desc">전체 44건 중 41건 (93.2%) 사전 포착</div>
      </div>
      <div class="card">
        <div class="kpi-label">조기 경보 리드타임 (중앙값)</div>
        <div class="kpi-value">{{ data.overview.median_lead_time_min }}분 전</div>
        <div class="kpi-desc">진행 중 웨이퍼 Lot 보호 골든타임 확보</div>
      </div>
      <div class="card">
        <div class="kpi-label">노이즈 필터링 오탐 저감</div>
        <div class="kpi-value">-{{ data.overview.fp_reduced.toLocaleString() }}건</div>
        <div class="kpi-desc">5-Step 이동평균 필터 적용 효과</div>
      </div>
    </div>

    <div class="card">
      <h3>End-to-End 분석 및 시스템 아키텍처</h3>
      <table class="data-table">
        <thead>
          <tr><th>단계</th><th>핵심 작업 내용</th><th>주요 산출물 및 성과</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Phase 1</strong></td>
            <td>1.76GB 센서 로그 경량화, 4초-1초 범위 매칭 및 연쇄 알람 에피소드 병합</td>
            <td>Parquet(97.8MB) 변환, 282개 독립 고장 에피소드, 공정 물리 파생변수 구축</td>
          </tr>
          <tr>
            <td><strong>Phase 2</strong></td>
            <td>Event-Split 시계열 분할 LightGBM 학습, 임계값(0.1943) 및 5-Step 필터 최적화</td>
            <td>ROC-AUC 0.8791 달성, 단발성 오탐 5,404건 감소, 에피소드 탐지율 93.2%</td>
          </tr>
          <tr>
            <td><strong>Phase 3</strong></td>
            <td>조기 경보 리드타임 산출, TreeSHAP 근본 원인 분석, 미탐지 3건 오차 진단</td>
            <td>중앙값 31.0분 전 경보, 진공 변동(std20)→냉각 압력 이탈(dev100) 인과 규명</td>
          </tr>
          <tr>
            <td><strong>Phase 4</strong></td>
            <td>Django REST API + Vue 3 + Chart.js 기반 포트폴리오 웹 대시보드 구현</td>
            <td>단계별 분석 리포트 및 Episode #206 시계열 궤적 인터랙티브 시각화</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
defineProps(['data'])
</script>

<style scoped>
.hero { background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); border: 1px solid #334155; border-radius: 16px; padding: 40px 32px; margin-bottom: 28px; }
.hero h1 { font-size: 2rem; color: #f8fafc; margin: 12px 0 14px; }
.hero p { color: #cbd5e1; max-width: 780px; margin-bottom: 24px; }
.hero-actions { display: flex; gap: 12px; flex-wrap: wrap; }
.btn-primary { background: #0ea5e9; color: #0f172a; font-weight: 700; padding: 10px 18px; border-radius: 8px; text-decoration: none; }
.btn-secondary { background: #334155; color: #f8fafc; font-weight: 600; padding: 10px 18px; border-radius: 8px; text-decoration: none; }
</style>