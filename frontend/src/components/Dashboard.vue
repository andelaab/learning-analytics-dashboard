<template>
  <!-- KPI CARDS -->
  <v-row>
    <v-col cols="12" md="3">
      <v-card class="pa-4 kpi-card" color="blue-lighten-1" dark>
        <div class="text-h6">Students</div>
        <div class="text-h4 font-weight-bold">
          {{ kpis?.total_students ?? "—" }}
        </div>
      </v-card>
    </v-col>

    <v-col cols="12" md="3">
      <v-card class="pa-4 kpi-card" color="green-lighten-1" dark>
        <div class="text-h6">Avg Score</div>
        <div class="text-h4 font-weight-bold">
          {{
            kpis?.avg_exam_score != null ? kpis.avg_exam_score.toFixed(1) : "—"
          }}
        </div>
      </v-card>
    </v-col>

    <!-- NEW KPI: Avg Attendance -->
    <v-col cols="12" md="3">
      <v-card class="pa-4 kpi-card" color="teal-lighten-1" dark>
        <div class="text-h6">Avg Attendance</div>
        <div class="text-h4 font-weight-bold">
          {{
            kpis?.avg_attendance != null
              ? kpis.avg_attendance.toFixed(1) + "%"
              : "—"
          }}
        </div>
      </v-card>
    </v-col>

    <!-- NEW KPI: Avg Hours Studied -->
    <v-col cols="12" md="3">
      <v-card class="pa-4 kpi-card" color="indigo-lighten-1" dark>
        <div class="text-h6">Avg Hours Studied</div>
        <div class="text-h4 font-weight-bold">
          {{
            kpis?.avg_hours_studied != null
              ? kpis.avg_hours_studied.toFixed(1)
              : "—"
          }}
        </div>
      </v-card>
    </v-col>

    <v-col cols="12" md="3">
      <v-card class="pa-4 kpi-card" color="orange-lighten-1" dark>
        <div class="text-h6">DL R²</div>
        <div class="text-h4 font-weight-bold">
          {{
            metrics?.deep_learning?.r2 != null
              ? metrics.deep_learning.r2.toFixed(2)
              : "—"
          }}
        </div>
      </v-card>
    </v-col>

    <v-col cols="12" md="3">
      <v-card class="pa-4 kpi-card" color="purple-lighten-1" dark>
        <div class="text-h6">RF R²</div>
        <div class="text-h4 font-weight-bold">
          {{
            metrics?.random_forest?.r2 != null
              ? metrics.random_forest.r2.toFixed(2)
              : "—"
          }}
        </div>
      </v-card>
    </v-col>
  </v-row>

  <!-- WARNING IF BACKEND DOWN -->
  <v-alert
    v-if="error"
    class="mt-4"
    type="warning"
    variant="tonal"
    border="start"
    title="Backend nije dostupan"
    :text="error"
  />

  <!-- TABS -->
  <v-card class="mt-6">
    <v-tabs v-model="tab" bg-color="primary" dark>
      <v-tab value="eda1">EDA – Brojevi</v-tab>
      <v-tab value="eda2">EDA – Grafovi</v-tab>
      <v-tab value="pred">Predikcija</v-tab>
    </v-tabs>

    <v-card-text>
      <v-window v-model="tab">
        <!-- TAB 1 -->
        <v-window-item value="eda1">
          <v-row>
            <v-col cols="12" md="6">
              <v-card class="pa-4">
                <div class="text-h6 mb-2">Dataset KPI</div>
                <v-list density="compact">
                  <v-list-item
                    title="Total students"
                    :subtitle="kpis?.total_students ?? '—'"
                  />
                  <v-list-item
                    title="Avg Exam Score"
                    :subtitle="
                      kpis?.avg_exam_score != null
                        ? kpis.avg_exam_score.toFixed(2)
                        : '—'
                    "
                  />
                  <v-list-item
                    title="Avg Attendance"
                    :subtitle="
                      kpis?.avg_attendance != null
                        ? kpis.avg_attendance.toFixed(2) + '%'
                        : '—'
                    "
                  />
                  <v-list-item
                    title="Avg Hours Studied"
                    :subtitle="
                      kpis?.avg_hours_studied != null
                        ? kpis.avg_hours_studied.toFixed(2)
                        : '—'
                    "
                  />
                  <v-list-item
                    title="Min Score"
                    :subtitle="kpis?.min_exam_score ?? '—'"
                  />
                  <v-list-item
                    title="Max Score"
                    :subtitle="kpis?.max_exam_score ?? '—'"
                  />
                </v-list>
              </v-card>
            </v-col>

            <v-col cols="12" md="6">
              <v-card class="pa-4">
                <div class="text-h6 mb-2">Model Metrics</div>
                <v-list density="compact">
                  <v-list-item
                    title="Random Forest"
                    :subtitle="
                      metrics?.random_forest
                        ? `MAE ${metrics.random_forest.mae.toFixed(2)} | RMSE ${metrics.random_forest.rmse.toFixed(2)} | R² ${metrics.random_forest.r2.toFixed(2)}`
                        : '—'
                    "
                  />
                  <v-list-item
                    title="Deep Learning"
                    :subtitle="
                      metrics?.deep_learning
                        ? `MAE ${metrics.deep_learning.mae.toFixed(2)} | RMSE ${metrics.deep_learning.rmse.toFixed(2)} | R² ${metrics.deep_learning.r2.toFixed(2)}`
                        : '—'
                    "
                  />
                </v-list>
              </v-card>
            </v-col>
          </v-row>
        </v-window-item>

        <!-- TAB 2 -->
        <v-window-item value="eda2">
          <v-row>
            <!-- existing plot 1 -->
            <v-col cols="12" md="6">
              <v-card class="pa-4">
                <div class="text-h6 mb-2">Exam Score Distribution</div>

                <v-skeleton-loader v-if="loadingPlots" type="image" />
                <v-img
                  v-else
                  :src="plotUrl(distPlot)"
                  cover
                  height="360"
                  class="rounded"
                >
                  <template #placeholder>
                    <v-skeleton-loader type="image" />
                  </template>
                </v-img>

                <v-alert
                  v-if="!loadingPlots && !distPlot"
                  class="mt-3"
                  type="info"
                  variant="tonal"
                  text="Nisam našao graf u artifacts. Provjeri da postoji 'eda_exam_score_distribution.png'."
                />
              </v-card>
            </v-col>

            <!-- existing plot 2 -->
            <v-col cols="12" md="6">
              <v-card class="pa-4">
                <div class="text-h6 mb-2">RF Feature Importance</div>

                <v-skeleton-loader v-if="loadingPlots" type="image" />
                <v-img
                  v-else
                  :src="plotUrl(fiPlot)"
                  cover
                  height="360"
                  class="rounded"
                >
                  <template #placeholder>
                    <v-skeleton-loader type="image" />
                  </template>
                </v-img>

                <v-alert
                  v-if="!loadingPlots && !fiPlot"
                  class="mt-3"
                  type="info"
                  variant="tonal"
                  text="Nisam našao graf u artifacts. Provjeri da postoji 'rf_feature_importance_top15.png'."
                />
              </v-card>
            </v-col>

            <!-- NEW plot 3: Heatmap -->
            <v-col cols="12" md="6">
              <v-card class="pa-4">
                <div class="text-h6 mb-2">Correlation Heatmap</div>

                <v-skeleton-loader v-if="loadingPlots" type="image" />
                <v-img
                  v-else
                  :src="plotUrl(heatmapPlot)"
                  cover
                  height="360"
                  class="rounded"
                >
                  <template #placeholder>
                    <v-skeleton-loader type="image" />
                  </template>
                </v-img>

                <v-alert
                  v-if="!loadingPlots && !heatmapPlot"
                  class="mt-3"
                  type="info"
                  variant="tonal"
                  text="Nisam našao graf. Provjeri da postoji 'eda_correlation_heatmap.png'."
                />
              </v-card>
            </v-col>

            <!-- NEW plot 4: Scatter -->
            <v-col cols="12" md="6">
              <v-card class="pa-4">
                <div class="text-h6 mb-2">Hours Studied vs Exam Score</div>

                <v-skeleton-loader v-if="loadingPlots" type="image" />
                <v-img
                  v-else
                  :src="plotUrl(scatterPlot)"
                  cover
                  height="360"
                  class="rounded"
                >
                  <template #placeholder>
                    <v-skeleton-loader type="image" />
                  </template>
                </v-img>

                <v-alert
                  v-if="!loadingPlots && !scatterPlot"
                  class="mt-3"
                  type="info"
                  variant="tonal"
                  text="Nisam našao graf. Provjeri da postoji 'eda_scatter_hours_vs_score.png'."
                />
              </v-card>
            </v-col>
          </v-row>
        </v-window-item>

        <!-- TAB 3 -->
        <v-window-item value="pred">
          <v-row>
            <v-col cols="12" lg="7">
              <v-card class="pa-6">
                <div class="text-h6 mb-4">Predikcija uspjeha</div>

                <v-row>
                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model.number="form.Hours_Studied"
                      label="Hours Studied"
                      type="number"
                    />
                  </v-col>
                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model.number="form.Attendance"
                      label="Attendance (%)"
                      type="number"
                    />
                  </v-col>

                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model.number="form.Sleep_Hours"
                      label="Sleep Hours"
                      type="number"
                    />
                  </v-col>
                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model.number="form.Previous_Scores"
                      label="Previous Scores"
                      type="number"
                    />
                  </v-col>

                  <v-col cols="12" md="6">
                    <v-select
                      v-model="form.Motivation_Level"
                      :items="['Low', 'Medium', 'High']"
                      label="Motivation Level"
                    />
                  </v-col>
                  <v-col cols="12" md="6">
                    <v-select
                      v-model="form.Access_to_Resources"
                      :items="['Low', 'Medium', 'High']"
                      label="Access to Resources"
                    />
                  </v-col>

                  <v-col cols="12" md="6">
                    <v-select
                      v-model="form.Parental_Involvement"
                      :items="['Low', 'Medium', 'High']"
                      label="Parental Involvement"
                    />
                  </v-col>
                  <v-col cols="12" md="6">
                    <v-select
                      v-model="form.Internet_Access"
                      :items="['Yes', 'No']"
                      label="Internet Access"
                    />
                  </v-col>

                  <v-col cols="12" md="6">
                    <v-select
                      v-model="form.Gender"
                      :items="['Male', 'Female']"
                      label="Gender"
                    />
                  </v-col>
                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model.number="form.Tutoring_Sessions"
                      label="Tutoring Sessions"
                      type="number"
                    />
                  </v-col>
                </v-row>

                <v-btn
                  :loading="predicting"
                  color="primary"
                  class="mt-2"
                  @click="doPredict"
                >
                  Predict
                </v-btn>

                <v-alert
                  v-if="predictError"
                  class="mt-3"
                  type="error"
                  variant="tonal"
                  :text="predictError"
                />
              </v-card>
            </v-col>

            <v-col cols="12" lg="5">
              <v-card class="pa-6">
                <div class="text-h6 mb-3">Rezultat</div>

                <v-row>
                  <v-col cols="12">
                    <v-card color="blue-lighten-1" dark class="pa-4">
                      <div class="text-subtitle-1">Random Forest</div>
                      <div class="text-h4 font-weight-bold">
                        {{ rfPred ?? "—" }}
                      </div>
                    </v-card>
                  </v-col>

                  <v-col cols="12">
                    <v-card color="green-lighten-1" dark class="pa-4">
                      <div class="text-subtitle-1">Deep Learning</div>
                      <div class="text-h4 font-weight-bold">
                        {{ dlPred ?? "—" }}
                      </div>
                    </v-card>
                  </v-col>
                </v-row>

                <!-- WOW additions -->
                <v-divider class="my-4" />

                <div class="text-subtitle-1 mb-2">
                  Final prediction (avg):
                  <strong>{{ finalPred ?? "—" }}</strong>
                </div>

                <div class="text-subtitle-2 mb-3">
                  Recommended model:
                  <strong>{{ recommendedModel }}</strong>
                </div>

                <v-progress-linear
                  :model-value="finalPred ? Number(finalPred) : 0"
                  height="12"
                  rounded
                  color="primary"
                >
                  <template #default>
                    <span style="font-size: 12px">
                      {{ finalPred ?? "—" }}/100
                    </span>
                  </template>
                </v-progress-linear>

                <v-divider class="my-4" />
                <div class="text-body-2 text-medium-emphasis">
                  Predikcije su u rasponu 0–100. DL model ti je trenutno točniji
                  prema MAE/R².
                </div>
              </v-card>
            </v-col>
          </v-row>
        </v-window-item>
      </v-window>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import axios from "axios";

const API = "http://127.0.0.1:8000";

const tab = ref("eda1");

const kpis = ref(null);
const metrics = ref(null);
const error = ref("");

const plots = ref([]);
const loadingPlots = ref(true);

const distPlot = ref("");
const fiPlot = ref("");
const heatmapPlot = ref("");
const scatterPlot = ref("");

const predicting = ref(false);
const predictError = ref("");
const rfPred = ref(null);
const dlPred = ref(null);

// WOW computed values
const finalPred = computed(() => {
  if (rfPred.value == null || dlPred.value == null) return null;
  const v = (parseFloat(rfPred.value) + parseFloat(dlPred.value)) / 2;
  return v.toFixed(1);
});

const recommendedModel = computed(() => {
  // U tvom slučaju DL je bolji po MAE i R2
  return "Deep Learning";
});

// Minimal form (ostale vrijednosti ćemo setati default)
const form = ref({
  Hours_Studied: 20,
  Attendance: 85,
  Parental_Involvement: "Medium",
  Access_to_Resources: "Medium",
  Extracurricular_Activities: "Yes",
  Sleep_Hours: 7,
  Previous_Scores: 70,
  Motivation_Level: "Medium",
  Internet_Access: "Yes",
  Tutoring_Sessions: 1,
  Family_Income: "Medium",
  Teacher_Quality: "Medium",
  School_Type: "Public",
  Peer_Influence: "Neutral",
  Physical_Activity: 3,
  Learning_Disabilities: "No",
  Parental_Education_Level: "College",
  Distance_from_Home: "Near",
  Gender: "Male",
});

function plotUrl(name) {
  if (!name) return "";
  return `${API}/plots/${name}?t=${Date.now()}`;
}

async function loadAll() {
  try {
    error.value = "";
    const [k, m] = await Promise.all([
      axios.get(`${API}/kpis`),
      axios.get(`${API}/metrics`),
    ]);
    kpis.value = k.data;
    metrics.value = m.data;
  } catch (e) {
    error.value =
      "Provjeri da backend radi na 127.0.0.1:8000 (uvicorn main:app --reload --port 8000).";
  }
}

async function loadPlots() {
  loadingPlots.value = true;
  try {
    const res = await axios.get(`${API}/plots`);
    plots.value = res.data.plots || [];

    distPlot.value =
      plots.value.find((p) => p === "eda_exam_score_distribution.png") ||
      plots.value.find(
        (p) => p.includes("exam_score") && p.includes("distribution"),
      ) ||
      "";

    fiPlot.value =
      plots.value.find((p) => p === "rf_feature_importance_top15.png") ||
      plots.value.find((p) => p.includes("feature_importance")) ||
      "";

    heatmapPlot.value =
      plots.value.find((p) => p === "eda_correlation_heatmap.png") ||
      plots.value.find((p) => p.includes("heatmap")) ||
      "";

    scatterPlot.value =
      plots.value.find((p) => p === "eda_scatter_hours_vs_score.png") ||
      plots.value.find((p) => p.includes("scatter") && p.includes("hours")) ||
      "";
  } catch (e) {
    distPlot.value = "";
    fiPlot.value = "";
    heatmapPlot.value = "";
    scatterPlot.value = "";
  } finally {
    loadingPlots.value = false;
  }
}

async function doPredict() {
  predicting.value = true;
  predictError.value = "";
  try {
    const res = await axios.post(`${API}/predict`, form.value);
    rfPred.value = res.data.rf_pred?.toFixed(1);
    dlPred.value = res.data.dl_pred?.toFixed(1);
  } catch (e) {
    predictError.value =
      "Predikcija nije uspjela. Provjeri da backend radi i da /predict prima sve tražene kolone.";
  } finally {
    predicting.value = false;
  }
}

onMounted(async () => {
  await loadAll();
  await loadPlots();
});
</script>

<style scoped>
.kpi-card {
  border-radius: 14px;
}
</style>
