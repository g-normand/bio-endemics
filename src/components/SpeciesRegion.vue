<template>
<b-container fluid class="h-100 bg-light overflow-auto" id="specieslist">
  <b-row class="h-100">
    <b-col class="h-100 d-flex flex-column py-2">
       <b-card v-if="region && region.name">
         <b-card-body>
           <h3>Your checklist for {{ region.name }} ({{nb_species_seen}} / {{ region_list.length }})</h3>
           <p>{{ region.description }}<br />
           <b v-if="region.url">More information about the list  : <a :href="region.url" 
                target="_blank">here</a></b>
           </p>
           <!-- Species grid: 3 per row on phones, 4 per row otherwise -->
          <div class="species-grid" v-if="showTable == false">
            <div
              v-for="sp in region_list"
              :key="sp.species_code || sp.scientific_name"
              class="species-tile"
              role="button"
              tabindex="0"
              @click="openDetail(sp)"
              @keyup.enter="openDetail(sp)"
            >
              <div class="species-tile-img">
                <img
                  :src="'https://birdalbum.com/img/t/' + lowerName(sp.english_name) + '.webp?v=db557466'"
                  alt="No illustration in BirdAlbum"
                >
                <span v-if="sp.seen" class="seen-badge" title="Visto">
                  <b-icon icon="check-lg" />
                </span>
              </div>
              <div class="species-tile-name">{{ sp.cornell_name }}</div>
              <div class="species-tile-sci">{{ sp.scientific_name }}</div>
            </div>
          </div>

          <!-- Detail popup for a clicked species -->
          <b-modal
            id="species-detail"
            v-model="showDetail"
            size="md"
            centered
            scrollable
            hide-footer
            :title="selected ? selected.english_name : ''"
          >
            <div v-if="selected">
             <p class="mb-1">
                  <b-link :href="'https://ebird.org/species/' + selected.species_code"  target="_blank">{{ selected.english_name }}</b-link>  <i>{{ selected.scientific_name }}</i>                
              </p>
              <a v-if="selected.seen"
                 :href="'https://ebird.org/lifelist?time=life&spp=' + selected.species_code " 
                target="_blank"
              >
                See my lists
            </a>
            </div>
          </b-modal>

          <b-table id="species_table" v-if="showTable"
             hover             
             responsive
             :fields="[
               { key: 'seen', label: 'Seen', sortable: true },
               { key: 'english_name', label: 'English name', sortable: true },
               { key: 'lifelist', label: 'Life lists'  },
             ]"
             :items="region_list"
             :tbody-tr-class="rowClass"
           >
             <template #cell(seen)="sp">
               <template v-if="sp.item.seen">
                 <b-icon icon="check-square" variant="success" />
               </template>
               <template v-else>
                 <b-icon icon="square" />
               </template>
             </template>
             <template #cell(english_name)="sp">
               <b-link
                 :href="'https://ebird.org/species/' + sp.item.species_code " 
                target="_blank"
              >
                {{ sp.value }}
              </b-link>
            </template>
             <template #cell(lifelist)="sp">
              <b-link v-if="sp.item.seen"
                 :href="'https://ebird.org/lifelist?time=life&spp=' + sp.item.species_code " 
                target="_blank"
              >
                My Lists
              </b-link>
            </template>
          </b-table>
        </b-card-body>
      </b-card>
      <b-card fluid class="h-100 bg-light" v-if="!region.name">
        Please select a country and then a region.<br /><br />
        Most of the regions are EBA from <a href="https://en.wikipedia.org/wiki/List_of_endemic_bird_areas_of_the_world" target="_blank">Bird Life</a>.<br />
        
        Illustrations: <a href="https://birdalbum.com/" target="_blank">Bird Album</a>  (<a href="https://github.com/alchaincyf/huashu-bird-sticker" target="_blank">ver github</a>), CC BY 4.0<br />
        There are 5 illustrations missing (Lilacine Amazon, Maranon Antshrike, Black-billed Cnemoscopus, Colombian Grebe, Junin Rail)
        <br />
        <b-button v-b-modal.modal-upload size="sm" variant="outline-secondary">
          Upload again my data
        </b-button>
      </b-card>
    </b-col>
  </b-row>
</b-container>
</template>
<script setup>
import { eventBus } from "../main";
import species_list from "../assets/species_list.json";
</script>

<script>
export default {
  data() {
    return {
      species_list: species_list,
      region_list: [],
      user_species: [],
      showDetail: false,
      showTable: false,
      nb_species_seen: 0,
    }
  },
  props: ['region'],
  methods: {
    openDetail(sp) {
      this.selected = sp;
      this.showDetail = true;
    },
    species_list_table() {
        this.region_list = this.species_list
          .filter((s) => s.region.includes(this.region.name));
        this.region_list.map(sp => sp.seen = this.user_species.indexOf(sp.scientific_name) >= 0);
        this.compute_nb_species_seen();
    },
    compute_nb_species_seen(){
      this.nb_species_seen = this.species_list
            .filter((s) => s.region.includes(this.region.name) & s.seen).length;
    },
    rowClass(item, type) {
      if (item && type === 'row') {
        if (item.seen === true) {
          return 'table-active'
        } else {
          return 'not-checked-species'
        } 
      } else {
        return null
      }
    },
    lowerName(name) {
	    return name.toLowerCase()
		.replace(/['’]/g, '').replace('ñ', 'n')
		.replace(/\s+/g, '-');
     },
  },
  created: function() {
    eventBus.$on("userdata-changed", (data) => {
      this.user_species = data.species;
      this.species_list_table();
    });
  },
  watch: { 
    region: function(newVal, oldVal) { // watch it
      this.species_list_table();
    }
  }
};


</script>
