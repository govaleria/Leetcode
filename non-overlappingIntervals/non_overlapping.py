class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """

        # Si hay 0 o 1 intervalos, no hay solapamiento
        if len(intervals) <= 1:
            return 0

        # Ordenar intervalos por tiempo de finalización (end)
        # Complejidad → O(n log n)
        intervals.sort(key=lambda x: x[1])

        # Guardamos el final del último intervalo aceptado
        prev_end = intervals[0][1]

        # contador de intervalos que debemos eliminar
        removals = 0

        # Recorremos los intervalos desde el segundo
        # Este recorrido es lineal → O(n)
        for i in range(1, len(intervals)):

            start, end = intervals[i]

            # Si el intervalo actual empieza antes de que termine el anterior
            # hay solapamiento
            if start < prev_end:

                # debemos eliminar uno
                removals += 1

            else:
                # no hay solapamiento
                # actualizamos el final del intervalo aceptado
                prev_end = end

        # Complejidad total:
        # Ordenamiento → O(n log n)
        # Recorrido → O(n)
        # Total → O(n log n)

        # Espacio:
        # Solo variables auxiliares
        # Complejidad espacial → O(1)

        return removals