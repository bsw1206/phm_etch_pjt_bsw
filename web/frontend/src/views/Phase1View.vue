<template>
  <div>
    <h2 class="page-title">1주차: 데이터 정제 및 에피소드 단위 라벨링</h2>
    <p class="page-sub">대용량 원시 설비 로그를 경량화하고, 비동기 고장 기록을 독립 고장 사건(Episode) 단위로 구조화했습니다.</p>

    <div class="grid-4">
      <div class="card">
        <div class="kpi-label">원본 파일 → Parquet 경량화</div>
        <div class="kpi-value">{{ data.phase1.parquet_size_mb }} MB</div>
        <div class="kpi-desc">원본 {{ data.phase1.csv_size_gb }} GB 대비 약 94% 용량 절감</div>
      </div>
      <div class="card">
        <div class="kpi-label">원본 고장 로그 → 독립 에피소드</div>
        <div class="kpi-value">{{ data.phase1.clustered_episodes }}건</div>
        <div class="kpi-desc">연쇄 알람 {{ data.phase1.raw_fault_logs }}건을 사건 단위로 병합</div>
      </div>
      <div class="card">
        <div class="kpi-label">고장 전조 라벨링 윈도우</div>
        <div class="kpi-value">{{ data.phase1.pre_fault_window_sec }}초</div>
        <div class="kpi-desc">설비 정지 직전 약 33.3분 구간 타겟 지정</div>
      </div>
      <div class="card">
        <div class="kpi-label">정제 완료 학습 데이터셋</div>
        <div class="kpi-value">{{ (data.phase1.processed_rows / 10000).toFixed(1) }}만 행</div>
        <div class="kpi-desc">{{ data.phase1.sensor_interval_sec }}초 간격 핵심 물리 센서 추출</div>
      </div>
    </div>

    <div class="card">
      <h3>핵심 데이터 엔지니어링 파이프라인</h3>
      <table class="data-table">
        <thead>
          <tr><th>처리 단계</th><th>기존 문제점</th><th>적용 기법 및 해결 결과</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 대용량 I/O 최적화</strong></td>
            <td>506만 행(1.76GB) CSV 로딩 시 메모리 과부하 및 병목 발생</td>
            <td>분석 대상 핵심 센서만 선별해 컬럼 기반 Parquet(97.8MB)으로 변환, 로딩 시간 수 초 이내 단축</td>
          </tr>
          <tr>
            <td><strong>2. 비동기 시점 범위 매칭</strong></td>
            <td>센서(4초 주기)와 고장 로그(1초 단위)의 타임스탬프 불일치로 93% 누락</td>
            <td>이진 탐색(<code>np.searchsorted</code>)으로 고장 발생 직전 2,000초 구간 전체를 전조(<code>target=1</code>)로 매핑</td>
          </tr>
          <tr>
            <td><strong>3. 연쇄 알람 클러스터링</strong></td>
            <td>단일 고장 발생 시 알람이 연달아 발생해 평가 모수가 왜곡됨</td>
            <td><code>CLUSTER_GAP(20,000초)</code> 기준 연쇄 알람을 282개의 독립 <code>fault_event_id</code>로 통합</td>
          </tr>
          <tr>
            <td><strong>4. 공정 물리 파생변수</strong></td>
            <td>원시 센서 절대값만으로는 초기 드리프트와 장비 휴지기 구분 불가</td>
            <td>가동 플래그(<code>is_active</code>), 냉각·진공 잔차(<code>residual</code>), 100스텝 기준선 이탈(<code>dev100</code>), 20스텝 변동성(<code>std20</code>) 생성</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
defineProps(['data'])
</script>