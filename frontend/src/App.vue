<template>
  <v-app>
    <!-- SIDEBAR -->
    <v-navigation-drawer permanent width="260" color="primary">
      <v-list>
        <v-list-item class="pa-4">
          <v-list-item-title class="text-h6 text-white">
            🎓 StudentiProjekt
          </v-list-item-title>
        </v-list-item>

        <v-divider class="my-4" />

        <v-list-item prepend-icon="mdi-view-dashboard" title="Dashboard" />
        <v-list-item prepend-icon="mdi-chart-bar" title="Analytics" />
        <v-list-item prepend-icon="mdi-brain" title="Predikcija" />
      </v-list>
    </v-navigation-drawer>

    <!-- MAIN CONTENT -->
    <v-main>
      <v-container fluid class="pa-6">
        <Dashboard />
      </v-container>
    </v-main>
  </v-app>
</template>

<script setup>
import Dashboard from "./components/Dashboard.vue";
</script>
