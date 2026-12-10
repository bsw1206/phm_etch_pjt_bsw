import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import Phase1View from '../views/Phase1View.vue'
import Phase2View from '../views/Phase2View.vue'
import Phase3View from '../views/Phase3View.vue'
import IssuesView from '../views/IssuesView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/phase1', name: 'phase1', component: Phase1View },
    { path: '/phase2', name: 'phase2', component: Phase2View },
    { path: '/phase3', name: 'phase3', component: Phase3View },
    { path: '/issues', name: 'issues', component: IssuesView },
  ]
})

export default router