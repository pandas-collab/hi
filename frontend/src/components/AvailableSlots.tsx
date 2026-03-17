import React, { useEffect, useState } from 'react'
import axios from '../api/axios'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'

export default function AvailableSlots() {
  const [slots, setSlots] = useState([])
  useEffect(() => {
    axios.get('/slots').then(res => setSlots(res.data))
  }, [])
  return (
    <div>
      <h2>Available Slots</h2>
      {slots.map(s => (
        <Card key={s.id}>
          <CardHeader><CardTitle>{s.start_time}</CardTitle></CardHeader>
          <CardContent><button>Book</button></CardContent>
        </Card>
      ))}
    </div>
  )
}
