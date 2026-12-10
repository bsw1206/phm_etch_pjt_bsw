<template>
  <div>
    <h2 class="page-title">트러블슈팅 및 오차 분석 (Troubleshooting)</h2>
    <p class="page-sub">프로젝트 진행 중 발생한 3가지 핵심 데이터·모델 이슈와 공학적 해결 과정입니다.</p>

    <div class="card">
      <span class="tag tag-red">ISSUE 01 · 1주차 데이터 병합</span>
      <h3 style="margin-top: 8px;">1초 단위 정확 매칭으로 인한 고장 기록 93% 누락</h3>
      <p><strong>문제 상황:</strong> 설비 센서는 4초 간격으로 기록되고 고장 로그는 1초 단위로 기록되어, 타임스탬프가 완전히 일치하는 행만 병합하자 전체 360건의 고장 중 23건만 남고 나머지가 모두 유실되었습니다.</p>
      <p style="margin-top: 8px;"><strong>해결 과정:</strong> 고장 발생 시점 직전 <code>2,000초(PRE_FAULT_WINDOW)</code> 구간 전체를 이진 탐색으로 찾아 고장 전조(<code>target=1</code>)로 범위 라벨링하고, 인접한 연쇄 알람을 282개의 독립 에피소드로 묶어 전체 고장 이력을 100% 복원했습니다.</p>
    </div>

    <div class="card">
      <span class="tag tag-red">ISSUE 02 · 2주차 모델 일반화</span>
      <h3 style="margin-top: 8px;">소모품 누적 타이머의 '시간 암기(Time-Memory Leakage)' 현상</h3>
      <p><strong>문제 상황:</strong> 초기 모델 학습 시 소모품 누적 사용 시간 변수(<code>ETCHSOURCEUSAGE</code>, <code>ETCHAUXSOURCETIMER</code>)가 피처 중요도 1·2위를 독식하면서, 모델이 공정 물리 변화 대신 "특정 누적 시간이 되면 고장 난다"고 외워 미경험 테스트 셋에서 <code>ROC-AUC 0.4524</code>로 붕괴했습니다.</p>
      <p style="margin-top: 8px;"><strong>해결 과정:</strong> 시간 누수를 유발하는 누적 타이머 변수를 피처에서 전면 제거하고, 정상 기준선 대비 이탈도(<code>dev100</code>)와 단기 변동성(<code>std20</code>) 파생변수 중심으로 재학습하여 <code>ROC-AUC 0.8791</code>로 성능을 복원했습니다.</p>
    </div>

    <div class="card">
      <span class="tag tag-green">ISSUE 03 · 3주차 오차 분석</span>
      <h3 style="margin-top: 8px;">미탐지 3건(#198, #245, #275)의 원인 규명 및 적용 한계 도출</h3>
      <p><strong>문제 상황:</strong> 미경험 고장 44건 중 41건은 중앙값 31.0분 전에 탐지했으나, 나머지 3건은 고장 직전까지 예측 확률이 <code>0.128463</code>으로 고정되어 알람이 울리지 않았습니다.</p>
      <p style="margin-top: 8px;"><strong>해결 과정:</strong> 해당 3개 에피소드의 원시 센서를 역추적한 결과, 세 건 모두 <strong>장비 가동률(<code>is_active</code>) 0.0%의 대기 상태</strong>에서 압력·유량 표준편차(<code>0.0000</code>) 변동 없이 밸브·펌프 인터록이 순간 차단된 무전조 돌발 고장(Sudden Trip)임을 확인했습니다. 이를 통해 <strong>실제 공정 가동 중 발생하는 열화성 고장은 41건 전량(100%) 사전 포착</strong>했음을 입증했습니다.</p>
    </div>
  </div>
</template>