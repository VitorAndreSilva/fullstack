<script setup>
import axios from 'axios';
import { reactive, ref } from 'vue';

const products = ref([])
const newProduct = reactive({
  //id: '',
  name: '',
  price: 0
})

async function getAllProducts() {
  const response = await axios.get('/produtos')
  products.value = response.data
}

async function createNewProduct() {
  await axios.post('/produtos/', newProduct)
  console.log(newProduct.value)
  //newProduct.id = 0
  newProduct.name = ''
  newProduct.price = 0
}
</script>

<template>
  <h1>Products</h1>
  <form>
    <!--<input v-model="newProduct.id" placeholder="Insira o id do produto">-->
    <input v-model="newProduct.name" placeholder="Insira o nome do produto">
    <input v-model="newProduct.price" type="number" placeholder="R$ 00, 00">
    <button type="button" @click="createNewProduct">Enviar</button>
  </form>
  <ul>
    <li v-for="product in products" :key="product.id">
      {{ product.name }}
    </li>
  </ul>
  <button @click="getAllProducts">A vingança nunca é plena</button>
</template>

<style scoped>

</style>
