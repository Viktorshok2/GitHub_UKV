"""
3D модель упругого квантованного вакуума (12D-УКВ)
Основной код для численного моделирования
"""

import numpy as np

class UKV3DModel:
    def __init__(self, N=8, v=1.0):
        """Инициализация 3D модели"""
        self.N = N
        self.v = v
        # Создаём поле с флуктуациями вокруг v
        self.phi = v + 0.1 * np.random.randn(N, N, N)
    
    def metropolis_step(self):
        """Один шаг алгоритма Метрополиса"""
        # Выбираем случайную точку
        i, j, k = np.random.randint(0, self.N, size=3)
        old_value = self.phi[i, j, k]
        
        # Предлагаем новое значение
        new_value = old_value + 0.1 * np.random.randn()
        
        # Простое правило принятия
        if np.random.rand() < 0.5:
            self.phi[i, j, k] = new_value
    
    def simulate(self, steps=50):
        """Запуск симуляции"""
        for step in range(steps):
            # Одно сканирование решётки
            for _ in range(self.N**3):
                self.metropolis_step()
            
            # Вывод прогресса каждые 10 шагов
            if step % 10 == 0:
                mean_abs = np.mean(np.abs(self.phi))
                print(f"Шаг {step}: ⟨|φ|⟩ = {mean_abs:.4f}")
        
        return self.phi
    
    def get_results(self):
        """Возвращает статистику"""
        return {
            'v': self.v,
            'mean_amplitude': float(np.mean(np.abs(self.phi))),
            'std_amplitude': float(np.std(np.abs(self.phi))),
            'mean_value': float(np.mean(self.phi))
        }