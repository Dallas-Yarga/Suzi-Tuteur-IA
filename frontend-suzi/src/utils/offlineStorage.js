/**
 * Offline Storage Utility using IndexedDB
 * Handles local storage of lessons, exercises, and sync queue
 */

const DB_NAME = 'suzi-offline-db';
const DB_VERSION = 1;

// Store names
const STORES = {
    LESSONS: 'lessons',
    EXERCISES: 'exercises',
    SYNC_QUEUE: 'syncQueue',
    USER_PROGRESS: 'userProgress'
};

let db = null;

/**
 * Initialize the IndexedDB database
 */
export const initDB = () => {
    return new Promise((resolve, reject) => {
        if (db) {
            resolve(db);
            return;
        }

        const request = indexedDB.open(DB_NAME, DB_VERSION);

        request.onerror = () => {
            console.error('Failed to open IndexedDB');
            reject(request.error);
        };

        request.onsuccess = () => {
            db = request.result;
            console.log('IndexedDB initialized successfully');
            resolve(db);
        };

        request.onupgradeneeded = (event) => {
            const database = event.target.result;

            // Lessons store - for downloaded lessons
            if (!database.objectStoreNames.contains(STORES.LESSONS)) {
                const lessonsStore = database.createObjectStore(STORES.LESSONS, { keyPath: 'id' });
                lessonsStore.createIndex('levelId', 'levelId', { unique: false });
                lessonsStore.createIndex('subjectId', 'subjectId', { unique: false });
            }

            // Exercises store - for cached exercises
            if (!database.objectStoreNames.contains(STORES.EXERCISES)) {
                const exercisesStore = database.createObjectStore(STORES.EXERCISES, { keyPath: 'id', autoIncrement: true });
                exercisesStore.createIndex('category', 'category', { unique: false });
                exercisesStore.createIndex('lessonId', 'lessonId', { unique: false });
            }

            // Sync queue - for pending operations to sync when back online
            if (!database.objectStoreNames.contains(STORES.SYNC_QUEUE)) {
                const syncStore = database.createObjectStore(STORES.SYNC_QUEUE, { keyPath: 'id', autoIncrement: true });
                syncStore.createIndex('type', 'type', { unique: false });
                syncStore.createIndex('createdAt', 'createdAt', { unique: false });
            }

            // User progress - local progress tracking
            if (!database.objectStoreNames.contains(STORES.USER_PROGRESS)) {
                database.createObjectStore(STORES.USER_PROGRESS, { keyPath: 'lessonId' });
            }
        };
    });
};

/**
 * Save a lesson for offline use
 */
export const saveLesson = async (lesson) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.LESSONS], 'readwrite');
        const store = transaction.objectStore(STORES.LESSONS);
        const request = store.put({ ...lesson, savedAt: Date.now() });

        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
};

/**
 * Get a lesson from offline storage
 */
export const getLesson = async (lessonId) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.LESSONS], 'readonly');
        const store = transaction.objectStore(STORES.LESSONS);
        const request = store.get(lessonId);

        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
};

/**
 * Get all offline lessons
 */
export const getAllLessons = async () => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.LESSONS], 'readonly');
        const store = transaction.objectStore(STORES.LESSONS);
        const request = store.getAll();

        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
};

/**
 * Save exercises for offline use
 */
export const saveExercises = async (category, exercises) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.EXERCISES], 'readwrite');
        const store = transaction.objectStore(STORES.EXERCISES);

        exercises.forEach((exercise, index) => {
            store.put({
                id: `${category}_${index}`,
                category,
                data: exercise,
                savedAt: Date.now()
            });
        });

        transaction.oncomplete = () => resolve();
        transaction.onerror = () => reject(transaction.error);
    });
};

/**
 * Get exercises by category from offline storage
 */
export const getExercisesByCategory = async (category) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.EXERCISES], 'readonly');
        const store = transaction.objectStore(STORES.EXERCISES);
        const index = store.index('category');
        const request = index.getAll(category);

        request.onsuccess = () => resolve(request.result.map(e => e.data));
        request.onerror = () => reject(request.error);
    });
};

/**
 * Add an operation to the sync queue (for when back online)
 */
export const addToSyncQueue = async (type, data) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.SYNC_QUEUE], 'readwrite');
        const store = transaction.objectStore(STORES.SYNC_QUEUE);
        const request = store.add({
            type,
            data,
            createdAt: Date.now(),
            synced: false
        });

        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
};

/**
 * Get all pending items in sync queue
 */
export const getSyncQueue = async () => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.SYNC_QUEUE], 'readonly');
        const store = transaction.objectStore(STORES.SYNC_QUEUE);
        const request = store.getAll();

        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
};

/**
 * Remove item from sync queue after successful sync
 */
export const removeFromSyncQueue = async (id) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.SYNC_QUEUE], 'readwrite');
        const store = transaction.objectStore(STORES.SYNC_QUEUE);
        const request = store.delete(id);

        request.onsuccess = () => resolve();
        request.onerror = () => reject(request.error);
    });
};

/**
 * Clear all sync queue items
 */
export const clearSyncQueue = async () => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.SYNC_QUEUE], 'readwrite');
        const store = transaction.objectStore(STORES.SYNC_QUEUE);
        const request = store.clear();

        request.onsuccess = () => resolve();
        request.onerror = () => reject(request.error);
    });
};

/**
 * Save user progress locally
 */
export const saveProgress = async (lessonId, progressData) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.USER_PROGRESS], 'readwrite');
        const store = transaction.objectStore(STORES.USER_PROGRESS);
        const request = store.put({
            lessonId,
            ...progressData,
            updatedAt: Date.now()
        });

        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
};

/**
 * Get user progress for a lesson
 */
export const getProgress = async (lessonId) => {
    const database = await initDB();
    return new Promise((resolve, reject) => {
        const transaction = database.transaction([STORES.USER_PROGRESS], 'readonly');
        const store = transaction.objectStore(STORES.USER_PROGRESS);
        const request = store.get(lessonId);

        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
};

/**
 * Check if we have any offline data
 */
export const hasOfflineData = async () => {
    try {
        const lessons = await getAllLessons();
        return lessons.length > 0;
    } catch {
        return false;
    }
};

/**
 * Get count of pending sync items
 */
export const getPendingSyncCount = async () => {
    try {
        const queue = await getSyncQueue();
        return queue.length;
    } catch {
        return 0;
    }
};

export default {
    initDB,
    saveLesson,
    getLesson,
    getAllLessons,
    saveExercises,
    getExercisesByCategory,
    addToSyncQueue,
    getSyncQueue,
    removeFromSyncQueue,
    clearSyncQueue,
    saveProgress,
    getProgress,
    hasOfflineData,
    getPendingSyncCount
};
