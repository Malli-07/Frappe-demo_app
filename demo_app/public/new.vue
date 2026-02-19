<!-- <script setup>
import { ref } from 'vue';
 
const message = ref('Frappe + Vue 3 is Live!');
const count = ref(0);
</script>
 
<template>
  <div class="vue-container">
    <h1 style="color: #5e64ff;">{{ message }}</h1>
    <p>This is a reactive Vue component inside a Frappe Page.</p>
    
    <button
      class="btn btn-primary"
      @click="count++">
      Count is: {{ count }}
    </button>
  </div>
</template>
 
<style scoped>
.vue-container {
  padding: 20px;
  text-align: center;
  background: #f8f9fa;
  border-radius: 8px;
  margin-top: 20px;
}
</style> -->
<template>
  <div class="borrow-page">

    
    <div class="card mb-4">
      <div class="card-body">
        <h5 class="card-title">User Identification</h5>

        <input
          v-model="user.user_id"
          class="form-control mb-2"
          placeholder="Enter User ID"
        />

        <input
          v-model="user.user_name"
          class="form-control mb-2"
          placeholder="Enter User Name"
        />

        <button
          class="btn btn-secondary"
          @click="validateUser"
        >
          Validate User
        </button>

        <p v-if="userError" class="text-danger mt-2">
          {{ userError }}
        </p>

        <p v-if="userValid" class="text-success mt-2">
          Valid User..
        </p>
      </div>
    </div>

    
    <h3 class="mb-3">Available Books</h3>

    <div v-if="loadingBooks" class="text-muted">
      Loading available books...
    </div>

    <div v-else-if="books.length === 0" class="text-muted">
      No books available right now.
    </div>

    <div v-else>
      <ul class="list-group mb-3">
        <li
          v-for="book in books"
          :key="book"
          class="list-group-item"
        >
          <label class="d-flex align-items-center gap-2">
            <input
              type="checkbox"
              v-model="selectedBooks"
              :value="book"
              :disabled="!userValid"
            />
            <span>{{ book }}</span>
          </label>
        </li>
      </ul>

      <button
        class="btn btn-primary"
        :disabled="!userValid || selectedBooks.length === 0 || submitting"
        @click="requestBorrow"
      >
        {{ submitting ? 'Submitting...' : 'Request Borrow' }}
      </button>
    </div>

    <hr class="my-4" />

    
    <h4 class="mb-3">Borrow Requests</h4>

    <div v-if="loadingRequests" class="text-muted">
      Loading your requests...
    </div>

    <div v-else-if="requests.length === 0" class="text-muted">
      You have not requested any books.
    </div>

    <div v-else>
      <div
        v-for="req in requests"
        :key="req.name"
        class="card mb-3"
      >
        <div class="card-body">
          <h6 class="card-title">
            {{ req.name }}
            <span class="badge bg-secondary ms-2">
              {{ req.status }}
            </span>
          </h6>

          <p class="mb-1">
            <strong>Date:</strong> {{ req.date }}
          </p>

          <p class="mb-1"><strong>Books:</strong></p>

          <ul class="mb-0">
            <li v-for="b in req.books" :key="b">
              {{ b }}
            </li>
          </ul>
        </div>
      </div>
    </div>

  </div>
</template>

<script>
export default {
  name: "LibraryUserPage",

  data() {
    return {
      
      user: {
        user_id: "",
        user_name: ""
      },
      userValid: false,
      userError: "",

      
      books: [],
      selectedBooks: [],
      loadingBooks: true,
      submitting: false,

      
      requests: [],
      loadingRequests: true
    }
  },

  mounted() {
    this.fetchAvailableBooks()
    this.fetchMyRequests()
  },

  methods: {
    
    validateUser() {
      this.userError = ""
      this.userValid = false

      frappe.call({
        method:
          "demo_app.library.doctype.borrow_history.borrow_history.validate_library_user",
        args: {
          user_id: this.user.user_id,
          user_name: this.user.user_name
        },
        callback: (r) => {
          if (!r.message.valid) {
            this.userError = r.message.message
            return
          }
          this.userValid = true
        }
      })
    },

    
    fetchAvailableBooks() {
      this.loadingBooks = true

      frappe.call({
        method:
          "demo_app.library.doctype.borrow_history.borrow_history.get_available_books",
        callback: (r) => {
          this.books = r.message || []
          this.loadingBooks = false
        }
      })
    },

    
    requestBorrow() {
  // stop if invalid
  if (!this.userValid || !this.selectedBooks.length) return

  // prevent double click
  if (this.submitting) return
  this.submitting = true

  frappe.call({
    method:
      "demo_app.library.doctype.borrow_history.borrow_history.create_borrow_request_manual",
    args: {
      user_id: this.user.user_id,
      books: this.selectedBooks
    },
    callback: (r) => {
      frappe.msgprint(
        `Borrow request ${r.message} submitted for approval`
      )

      // IMPORTANT: do NOT touch the document again
      this.selectedBooks = []
      this.submitting = false

      // just refresh lists
      this.fetchMyRequests()
      this.fetchAvailableBooks()
    }
  })
}
,
    
    fetchMyRequests() {
      this.loadingRequests = true

      frappe.call({
        method:
          "demo_app.library.doctype.borrow_history.borrow_history.get_my_borrow_requests",
        callback: (r) => {
          this.requests = r.message || []
          this.loadingRequests = false
        }
      })
    }
  }
}
</script>

<style scoped>
.borrow-page {
  max-width: 700px;
}
</style>
