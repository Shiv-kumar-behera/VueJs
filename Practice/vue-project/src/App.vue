<script setup>
import { ref } from 'vue';

//data
const name = ref('Shiv');
const href = ref('https://www.scrimba.com');
const disabled = ref(true);
const attributes = {
  id: 'big_emoji',
  class: 'waving',
};
const coding_years = ref(0);
const getFormattedDate = (date) => {
  const options = { year: 'numeric', month: 'long', day: 'numeric' };
  return date.toLocaleDateString('en-UK', options);
};
const username = ref('shiv');
const event = ref('dblclick');
const blockLeave = () => {
  alert("You can't leave!");
  console.log(coding_years.value);
  
};
const obj = ref({
  nested: { count: 0 },
  arr: ['foo', 'bar']
})
const mutateDeeply = () => {
  // these will work as expected.
  obj.value.nested.count++
  obj.value.arr.push('baz')
}
</script>

<template>
  <span v-bind="attributes">👋🏻</span>
  <h1>
    Hi, my name is
    <a :href="href + '/@' + username" v-on:click.prevent="blockLeave()">{{ name }}</a>
  </h1>
  <a :href target="_blank">
    <button :disabled>Click to visit my favourite website! If you can...</button>
  </a>
  <h2 v-on:[event]="coding_years++">
    {{ coding_years > 0 ? `I have been coding for ${coding_years} years!` : "I haven't started coding yet!" }}
  </h2>
  <h3>Today is 29 February 1993</h3>
  <h3 v-on:click="mutateDeeply()"> {{ obj.value.nested.count }}</h3>

</template>
