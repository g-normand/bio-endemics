<script setup>
import SpeciesRegion from './components/SpeciesRegion.vue'
import UploadFile from './components/UploadFile.vue'
import regions from "./assets/regions.json";
import logo_guiguide from "./assets/logo_guiguide.png";
import logo_zoziologie from "./assets/logo_zoziologie.svg";
</script>

<template>
  <UploadFile />

  <!-- 1. Countries -->
  <nav class="top-bar country-bar" aria-label="Países">
    <b-button squared size="sm" @click="resetRegion()">Reset filters</b-button>
    <b-button
      squared
      size="sm"
      v-for="c in countries"
      :key="c.name"
      :variant="c.name === current_country ? 'dark' : 'outline-dark'"
      @click="changeCountry(c.name)">
      {{ c.flag }} {{ c.name }}
    </b-button>
  </nav>

  <!-- 2. Regions of the selected country -->
  <nav class="top-bar region-bar" aria-label="Regiones">
    <b-button
      squared
      size="sm"
      v-for="r in regions_of_country"
      :key="r.region"
      class="regions-button"
      :class="{ 'current-regions-button': r.region === current_region.region }"
      @click="changeRegion(r)">
      <b-icon icon="binoculars" />
      {{ r.name }}
    </b-button>
    <span v-if="!regions_of_country.length" class="text-muted small py-1">
      No hay regiones para {{ current_country }} todavía.
    </span>
  </nav>

  <SpeciesRegion :region=current_region />


  <footer class="app-footer">
    <div class="bg-dark text-light align-items-center px-3 py-2 w-100 justify-content-between">
      Made with <b-icon icon="heart" /> by
      <a href="https://guiguide.alwaysdata.net/" target="_blank" title="guiguide.alwaysdata.net"
        ><b-img :src="logo_guiguide" class="zozio"></b-img>
      Guillaume Normand</a>. Inspired by 
      <a href="https://zoziologie.raphaelnussbaumer.com/see-your-observations/" target="_blank" title="zoziologie.com"
        ><b-img :src="logo_zoziologie" class="zozio"></b-img></a> and <a href="https://everybird.app/">Everybird</a>
    </div>
  </footer>
</template>

<script>
export default {
  data() {
    return {
      logo_zoziologie: logo_zoziologie,
      logo_guiguide: logo_guiguide,
      regions: regions,
      current_region: "Ecuador endemics",
      current_country: "Ecuador",
      countries: [
        { name: "Ecuador",   flag: "🇪🇨" },
        { name: "Venezuela", flag: "🇻🇪" },
        { name: "Brazil",   flag: "" },
        { name: "Colombia",  flag: "🇨🇴" },
        { name: "Peru",      flag: "🇵🇪" },
        { name: "Bolivia",   flag: "🇧🇴" },
        { name: "Paraguay",   flag: "" },
        { name: "Uruguay",   flag: "" },
        { name: "Chile",     flag: "🇨🇱" },
        { name: "Argentina", flag: "🇦🇷" },
      ],
    }
  },
  computed: {
    // A region can belong to several countries, so it can show up under each of them
    regions_of_country() {
      return this.regions.filter(r => this.countriesOf(r).includes(this.current_country));
    },
  },
  methods: {
    countriesOf(r) {
      return r.countries || (r.country ? [r.country] : []);
    },
    changeCountry(name) {
      this.current_country = name;
    },
    changeRegion(r) {
      this.current_region = r;
    },
    resetRegion() {
      this.current_region = "Ecuador endemics";
    }
  },
}
</script>
