import { useState, useEffect, useCallback } from 'react';
import { getSyncQueue, removeFromSyncQueue } from '../utils/offlineStorage';
import api from '../api/axios';

/**
 * Hook to detect online/offline status and handle sync
 */
export const useOnlineStatus = () => {
    const [isOnline, setIsOnline] = useState(navigator.onLine);
    const [isSyncing, setIsSyncing] = useState(false);
    const [pendingCount, setPendingCount] = useState(0);

    // Update pending count
    const updatePendingCount = useCallback(async () => {
        try {
            const queue = await getSyncQueue();
            setPendingCount(queue.length);
        } catch (e) {
            console.error('Error getting sync queue:', e);
        }
    }, []);

    // Sync pending items when back online
    const syncPendingItems = useCallback(async () => {
        if (!navigator.onLine || isSyncing) return;

        setIsSyncing(true);
        try {
            const queue = await getSyncQueue();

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
                        default:
                            console.warn('Unknown sync type:', item.type);
                    }

                    // Remove successfully synced item
                    await removeFromSyncQueue(item.id);
                } catch (error) {
                    console.error('Failed to sync item:', item, error);
                    // Keep in queue for next sync attempt
                }
            }

            await updatePendingCount();
        } catch (error) {
            console.error('Sync failed:', error);
        } finally {
            setIsSyncing(false);
        }
    }, [isSyncing, updatePendingCount]);

    useEffect(() => {
        const handleOnline = () => {
            setIsOnline(true);
            // Sync pending items when coming back online
            syncPendingItems();
        };

        const handleOffline = () => {
            setIsOnline(false);
        };

        window.addEventListener('online', handleOnline);
        window.addEventListener('offline', handleOffline);

        // Initial check
        updatePendingCount();

        return () => {
            window.removeEventListener('online', handleOnline);
            window.removeEventListener('offline', handleOffline);
        };
    }, [syncPendingItems, updatePendingCount]);

    return {
        isOnline,
        isSyncing,
        pendingCount,
        syncNow: syncPendingItems,
        updatePendingCount
    };
};

export default useOnlineStatus;
