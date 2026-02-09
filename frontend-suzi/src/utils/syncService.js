/**
 * Sync Service - Handles offline data synchronization
 */

import api from '../api/axios';
import {
    addToSyncQueue,
    getSyncQueue,
    removeFromSyncQueue,
    saveLesson,
    getAllLessons
} from './offlineStorage';

/**
 * Complete a lesson - works offline by queuing if necessary
 */
export const completeLesson = async (lessonId, isOnline = true) => {
    const payload = { lesson_id: lessonId };

    if (isOnline) {
        try {
            const response = await api.post('/cp/complete_lesson/', payload);
            return { success: true, data: response.data };
        } catch (error) {
            // If network error, queue for later
            if (!navigator.onLine || error.code === 'ERR_NETWORK') {
                await addToSyncQueue('lesson_complete', payload);
                return { success: true, queued: true };
            }
            throw error;
        }
    } else {
        // Offline mode - queue for later sync
        await addToSyncQueue('lesson_complete', payload);
        return { success: true, queued: true };
    }
};

/**
 * Submit exercise result - works offline
 */
export const submitExerciseResult = async (exerciseData, isOnline = true) => {
    if (isOnline) {
        try {
            const response = await api.post('/exercises/submit/', exerciseData);
            return { success: true, data: response.data };
        } catch (error) {
            if (!navigator.onLine || error.code === 'ERR_NETWORK') {
                await addToSyncQueue('exercise_result', exerciseData);
                return { success: true, queued: true };
            }
            throw error;
        }
    } else {
        await addToSyncQueue('exercise_result', exerciseData);
        return { success: true, queued: true };
    }
};

/**
 * Download lessons for offline use
 */
export const downloadLessonsForOffline = async (levelId) => {
    try {
        // Fetch curriculum tree
        const response = await api.get('/lessons/curriculum/');
        const curriculum = response.data;

        // Find the level and save all its lessons
        const level = curriculum.find(l => l.id === levelId);
        if (level) {
            for (const subject of level.subjects) {
                for (const lesson of subject.lessons) {
                    await saveLesson({
                        ...lesson,
                        levelId: level.id,
                        levelName: level.name,
                        subjectId: subject.id,
                        subjectName: subject.name
                    });
                }
            }
        }

        return { success: true, count: level?.subjects?.reduce((acc, s) => acc + s.lessons.length, 0) || 0 };
    } catch (error) {
        console.error('Failed to download lessons:', error);
        throw error;
    }
};

/**
 * Get offline lessons organized by subject
 */
export const getOfflineLessonsBySubject = async () => {
    const lessons = await getAllLessons();

    // Group by subject
    const grouped = {};
    for (const lesson of lessons) {
        const key = lesson.subjectName || 'Autre';
        if (!grouped[key]) {
            grouped[key] = [];
        }
        grouped[key].push(lesson);
    }

    return grouped;
};

/**
 * Check if we have offline content
 */
export const hasOfflineContent = async () => {
    const lessons = await getAllLessons();
    return lessons.length > 0;
};

/**
 * Sync all pending items (called when back online)
 */
export const syncAllPending = async () => {
    const queue = await getSyncQueue();
    const results = { success: 0, failed: 0 };

    for (const item of queue) {
        try {
            switch (item.type) {
                case 'lesson_complete':
                    await api.post('/cp/complete_lesson/', item.data);
                    break;
                case 'exercise_result':
                    await api.post('/exercises/submit/', item.data);
                    break;
                case 'progress_update':
                    await api.patch('/students/me/', item.data);
                    break;
            }

            await removeFromSyncQueue(item.id);
            results.success++;
        } catch (error) {
            console.error('Failed to sync item:', item, error);
            results.failed++;
        }
    }

    return results;
};

export default {
    completeLesson,
    submitExerciseResult,
    downloadLessonsForOffline,
    getOfflineLessonsBySubject,
    hasOfflineContent,
    syncAllPending
};
